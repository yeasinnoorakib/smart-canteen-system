import tkinter as tk
from auth import AuthSystem
from admin_dashboard import AdminDashboard
from staff_view import StaffDashboard
from config import DB_CONFIG
from database import DatabaseManager

BG_COLOR = "#B3DFE9"

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Canteen System")
        self.configure(bg=BG_COLOR)
        self.geometry("850x400")
        self.minsize(800, 600)          
        self.resizable(True, True)      

        self.current_frame = None
        self.show_login()

    def switch_frame(self, new_frame_class, *args):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = new_frame_class(self, *args)
        self.current_frame.pack(fill='both', expand=True)

    def show_login(self):
        self.switch_frame(AuthSystem, self.on_login_success)

    def on_login_success(self, user):
        if user['role'] == 'admin':
            self.switch_frame(AdminDashboard, user)
        elif user['role'] == 'staff':
            self.switch_frame(StaffDashboard, user)
        else:
            tk.Label(self, text="Unknown role", bg=BG_COLOR, fg='red').pack(pady=10)

def test_db_connection():
    try:
        db = DatabaseManager()
        print("Database connection successful!")
        db.close()
    except Exception as e:
        print(f"Database connection failed: {e}")

def main():
    test_db_connection()
    app = MainApp()
    app.mainloop()

if __name__ == '__main__':
    main()
