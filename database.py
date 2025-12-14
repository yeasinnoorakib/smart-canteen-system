import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG, TABLES

class DatabaseManager:
    def __init__(self):
        self.connection = None
        self.connect()
        self.initialize_database()

    def connect(self):
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            print("Database connection established")
        except Error as e:
            print(f"Error connecting to MySQL: {e}")

    def initialize_database(self):
        cursor = self.connection.cursor()
        try:
            for table_name, create_query in TABLES.items():
                cursor.execute(f"SHOW TABLES LIKE '{table_name}'")
                result = cursor.fetchone()
                if not result:
                    cursor.execute(create_query)
                    print(f"Table '{table_name}' created")
            self.connection.commit()
        except Error as e:
            print(f"Error initializing database: {e}")
        finally:
            cursor.close()

    def execute_query(self, query, params=None, fetch=False):
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            if fetch:
                return cursor.fetchall()
            self.connection.commit()
            return True
        except Error as e:
            print(f"Error executing query: {e}")
            return False
        finally:
            cursor.close()

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database connection closed")
