from flask import Flask, request, jsonify
from database import DatabaseManager
from functools import wraps
import jwt
import datetime
from config import MOBILE_API_SECRET
from utils import hash_password, generate_random_string  # Fixed imports
import qrcode
from io import BytesIO
import base64

app = Flask(__name__)
db = DatabaseManager()

# Authentication decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
            
        try:
            data = jwt.decode(token, MOBILE_API_SECRET, algorithms=["HS256"])
            current_user = data['user']
        except:
            return jsonify({'message': 'Token is invalid'}), 401
            
        return f(current_user, *args, **kwargs)
    return decorated

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'message': 'Username and password required'}), 400
    
    # Verify user credentials

    query = "SELECT id, username, role, password FROM users WHERE username = %s"
    user = db.execute_query(query, (username,), fetch=True)
    
    if not user:
        return jsonify({'message': 'Invalid credentials'}), 401
    
    user = user[0]
    
    if not user.get('password') or not hash_password_verify(user['password'], password):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    
    token = jwt.encode({
        'user': {
            'id': user['id'],
            'username': user['username'],
            'role': user['role']
        },
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }, MOBILE_API_SECRET)
    
    return jsonify({'token': token})


def hash_password_verify(stored_password, provided_password):
    try:
        salt, hashed = stored_password.split('$')
    except Exception:
        return False
    from utils import hash_password
    return stored_password == hash_password(provided_password, salt)

@app.route('/api/menu', methods=['GET'])
@token_required
def get_menu(current_user):
    query = "SELECT id, name, description, price, category, image_url FROM menu_items WHERE is_available = 1"
    menu_items = db.execute_query(query, fetch=True)
    
    return jsonify({'menu': menu_items})

@app.route('/api/order', methods=['POST'])
@token_required
def create_order(current_user):
    data = request.get_json()
    table_number = data.get('table_number')
    items = data.get('items')
    
    if not table_number or not items:
        return jsonify({'message': 'Table number and items are required'}), 400
    
    
    total_amount = 0
    for item in items:
        query = "SELECT price FROM menu_items WHERE id = %s"
        menu_item = db.execute_query(query, (item['menu_item_id'],), fetch=True)
        
        if not menu_item:
            return jsonify({'message': f"Invalid menu item ID: {item['menu_item_id']}"}), 400
            
        total_amount += menu_item[0]['price'] * item['quantity']
    
    
    order_query = """
    INSERT INTO orders (user_id, table_number, total_amount, status)
    VALUES (%s, %s, %s, 'pending')
    """
    cursor = db.connection.cursor()
    try:
        cursor.execute(order_query, (current_user['id'], table_number, total_amount))
        db.connection.commit()
        order_id = cursor.lastrowid
    except Exception as e:
        db.connection.rollback()
        return jsonify({'message': 'Failed to create order'}), 500
    finally:
        cursor.close()
    
    # Add order items
    for item in items:
        item_query = """
        INSERT INTO order_items (order_id, menu_item_id, quantity, unit_price)
        VALUES (%s, %s, %s, %s)
        """
        price_query = "SELECT price FROM menu_items WHERE id = %s"
        price = db.execute_query(price_query, (item['menu_item_id'],), fetch=True)[0]['price']
        
        db.execute_query(item_query, (order_id, item['menu_item_id'], item['quantity'], price))
    
    return jsonify({
        'message': 'Order created successfully',
        'order_id': order_id,
        'total_amount': total_amount
    })

@app.route('/api/order/<int:order_id>', methods=['GET'])
@token_required
def get_order(current_user, order_id):
    query = """
    SELECT o.id, o.table_number, o.total_amount, o.status, o.order_date,
           u.username as staff_name
    FROM orders o
    LEFT JOIN users u ON o.user_id = u.id
    WHERE o.id = %s AND (o.user_id = %s OR %s IN ('staff', 'admin'))
    """
    order = db.execute_query(query, (order_id, current_user['id'], current_user['role']), fetch=True)
    
    if not order:
        return jsonify({'message': 'Order not found or unauthorized'}), 404
    
    order = order[0]
    
    items_query = """
    SELECT oi.id, mi.name, oi.quantity, oi.unit_price
    FROM order_items oi
    JOIN menu_items mi ON oi.menu_item_id = mi.id
    WHERE oi.order_id = %s
    """
    items = db.execute_query(items_query, (order_id,), fetch=True)
    
    return jsonify({
        'order': order,
        'items': items
    })

@app.route('/api/qr/generate', methods=['POST'])
@token_required
def generate_qr(current_user):
    if current_user['role'] not in ['admin', 'staff']:
        return jsonify({'message': 'Unauthorized'}), 403
    
    data = request.get_json()
    table_number = data.get('table_number')
    
    if not table_number:
        return jsonify({'message': 'Table number is required'}), 400
    
    qr_data = f"SMART_CANTEEN:{table_number}:{generate_random_string(8)}"
    
    query = """
    INSERT INTO qr_codes (table_number, qr_code_data, is_active)
    VALUES (%s, %s, 1)
    """
    cursor = db.connection.cursor()
    try:
        cursor.execute(query, (table_number, qr_data))
        db.connection.commit()
        qr_id = cursor.lastrowid
    except Exception as e:
        db.connection.rollback()
        return jsonify({'message': 'Failed to generate QR code'}), 500
    finally:
        cursor.close()
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    img_bytes = BytesIO()
    img.save(img_bytes, format="PNG")
    img_bytes.seek(0)
    
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    
    return jsonify({
        'message': 'QR code generated successfully',
        'qr_id': qr_id,
        'qr_data': qr_data,
        'qr_image': img_base64
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
