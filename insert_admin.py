from database import DatabaseManager
from utils import hash_password

db = DatabaseManager()
username = 'akib'
password = 'akib2542'
hashed = hash_password(password)

query = """
INSERT INTO users (username, password, full_name, role, email, phone, is_active)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""
params = (username, hashed, 'Administrator', 'admin', 'admin@example.com', '1234567890', True)
db.execute_query(query, params)
db.close()
print("Admin user inserted.")