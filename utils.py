import hashlib
import os
import base64
import random
import string
from datetime import datetime, timedelta

def hash_password(password, salt=None):
    """Hash a password with a salt. Generate salt if not provided."""
    if not salt:
        salt = base64.b64encode(os.urandom(16)).decode('utf-8')
    hash_obj = hashlib.sha256()
    hash_obj.update(salt.encode() + password.encode())
    hashed = hash_obj.hexdigest()
    return f"{salt}${hashed}"

def verify_password(stored_password, provided_password):
    """Verify a stored password against one provided by user."""
    try:
        salt, hashed = stored_password.split('$')
    except ValueError:
        return False
    return stored_password == hash_password(provided_password, salt)

def generate_random_string(length=8):
    letters = string.ascii_uppercase + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

def predict_stock_usage(item_id, days=7):
    """A placeholder function to predict stock usage."""
    return 10 * days  # Placeholder logic, adjust as needed

def send_notification(recipient_id, message, notif_type="Info"):
    """Send a notification to the user (e.g., low stock, alert)."""
    from database import DatabaseManager
    db = DatabaseManager()
    
    query = """
    INSERT INTO notifications (type, recipient_id, message, created_at)
    VALUES (%s, %s, %s, NOW())
    """
    return db.execute_query(query, (notif_type, recipient_id, message))

def check_low_stock():
    """Check inventory for items below minimum stock and send notifications."""
    from database import DatabaseManager
    db = DatabaseManager()
    
    query = """
    SELECT i.name, i.quantity, i.min_quantity, i.supplier
    FROM inventory i
    WHERE i.quantity < i.min_quantity
    """
    low_stock_items = db.execute_query(query, fetch=True)
    
    if low_stock_items:
        message = "Low stock alert for the following items:\n"
        for item in low_stock_items:
            message += f"{item['name']} (Current: {item['quantity']}, Min: {item['min_quantity']})\n"
        
        query = "SELECT id FROM users WHERE role = 'admin' AND is_active = 1"
        admins = db.execute_query(query, fetch=True)
        
        for admin in admins:
            send_notification(admin['id'], message, "Stock")
    
    return len(low_stock_items)
