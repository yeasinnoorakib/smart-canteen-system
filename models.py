class User:
    def __init__(self, user_id=None, username=None, password=None, full_name=None, 
                 role=None, email=None, phone=None, is_active=True):
        self.id = user_id
        self.username = username
        self.password = password
        self.full_name = full_name
        self.role = role
        self.email = email
        self.phone = phone
        self.is_active = is_active

    def save(self):
        from database import DatabaseManager
        db = DatabaseManager()
        if self.id:
            query = """
            UPDATE users 
            SET username = %s, password = %s, full_name = %s, 
                role = %s, email = %s, phone = %s, is_active = %s
            WHERE id = %s
            """
            params = (
                self.username, self.password, self.full_name,
                self.role, self.email, self.phone, self.is_active, self.id
            )
        else:
            query = """
            INSERT INTO users 
            (username, password, full_name, role, email, phone, is_active)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = (
                self.username, self.password, self.full_name,
                self.role, self.email, self.phone, self.is_active
            )
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_by_id(user_id):
        from database import DatabaseManager
        db = DatabaseManager()
        query = "SELECT * FROM users WHERE id = %s"
        user_data = db.execute_query(query, (user_id,), fetch=True)
        
        if user_data:
            return User(**user_data[0])
        return None
