# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',
    'database': 'smart_canteen_db',
    'port': 3306
}
COLOR_THEMES = {
    'light': {
        'primary': '#4CAF50',       # Green
        'primary_dark': '#388E3C',  # Dark Green
        'secondary': '#2196F3',     # Blue
        'secondary_dark': '#1976D2', # Dark Blue
        'danger': '#f44336',        # Red
        'danger_dark': '#d32f2f',    # Dark Red
        'background': '#f5f5f5',     # Light gray
        'card_background': '#ffffff', # White
        'text': '#333333',           # Dark gray
        'text_light': '#666666',     # Medium gray
        'border': '#e0e0e0'         # Light border
    },
    'dark': {
        'primary': '#4CAF50',        # Green
        'primary_dark': '#388E3C',   # Dark Green
        'secondary': '#2196F3',      # Blue
        'secondary_dark': '#1976D2', # Dark Blue
        'danger': '#f44336',         # Red
        'danger_dark': '#d32f2f',    # Dark Red
        'background': '#2d2d2d',     # Dark gray
        'card_background': '#3a3a3a', # Dark card
        'text': '#ffffff',          # White
        'text_light': '#cccccc',     # Light gray
        'border': '#555555'         # Dark border
    }
}


ACTIVE_THEME = 'dark'  

# User roles
ROLES = ['admin', 'staff', 'customer']

# Mobile API secret key
MOBILE_API_SECRET = '123456'

# Tables creation SQL
TABLES = {
    'users': """
    CREATE TABLE users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL,
        full_name VARCHAR(100) NOT NULL,
        role ENUM('admin', 'staff', 'customer') NOT NULL,
        email VARCHAR(100),
        phone VARCHAR(20),
        is_active BOOLEAN DEFAULT TRUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ) ENGINE=InnoDB
    """,
    'menu_items': """
    CREATE TABLE menu_items (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        description TEXT,
        price DECIMAL(10,2) NOT NULL,
        category VARCHAR(50),
        is_available BOOLEAN DEFAULT TRUE,
        image_url VARCHAR(255),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ) ENGINE=InnoDB
    """,
    'inventory': """
    CREATE TABLE inventory (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        category VARCHAR(50),
        quantity DECIMAL(10,2) NOT NULL,
        unit VARCHAR(20) NOT NULL,
        min_quantity DECIMAL(10,2) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        supplier VARCHAR(100),
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB
    """,
    'orders': """
    CREATE TABLE orders (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        table_number VARCHAR(20) NOT NULL,
        total_amount DECIMAL(10,2) NOT NULL,
        status ENUM('pending', 'preparing', 'ready', 'delivered', 'cancelled') DEFAULT 'pending',
        order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    ) ENGINE=InnoDB
    """,
    'order_items': """
    CREATE TABLE order_items (
        id INT AUTO_INCREMENT PRIMARY KEY,
        order_id INT NOT NULL,
        menu_item_id INT NOT NULL,
        quantity INT NOT NULL,
        unit_price DECIMAL(10,2) NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id),
        FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
    ) ENGINE=InnoDB
    """,
    'qr_codes': """
    CREATE TABLE qr_codes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        table_number VARCHAR(20) NOT NULL,
        qr_code_data VARCHAR(255) NOT NULL,
        is_active BOOLEAN DEFAULT TRUE,
        generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ) ENGINE=InnoDB
    """,
    'notifications': """
    CREATE TABLE notifications (
        id INT AUTO_INCREMENT PRIMARY KEY,
        type ENUM('Info', 'Warning', 'Alert', 'Stock') NOT NULL,
        recipient_id INT,
        message TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        is_read BOOLEAN DEFAULT FALSE,
        FOREIGN KEY (recipient_id) REFERENCES users(id)
    ) ENGINE=InnoDB
    """
}
