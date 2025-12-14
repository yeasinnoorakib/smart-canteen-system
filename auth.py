import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
from utils import verify_password
from config import ROLES
from registration import RegistrationPage

class AuthSystem(ttk.Frame):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.master = master
        self.db = DatabaseManager()
        self.on_login_success = on_login_success
        self.current_frame = None
        self.login_btn = None
        self.username_entry = None
        self.password_entry = None

        self.setup_styles()
        self.setup_ui()
        self.show_login_frame()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TFrame', background='#f5f5f5')
        style.configure('TLabel', font=('Segoe UI', 11), background='#f5f5f5', foreground='#333')
        style.configure('TEntry', font=('Segoe UI', 11), fieldbackground='white')
        
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 18, 'bold'), 
                       foreground='#2c3e50')
        
        button_padding = (10, 5)
        
        style.configure('Primary.TButton',
                      font=('Segoe UI', 11, 'bold'),
                      background='#3498db',
                      foreground='white',
                      padding=button_padding,
                      borderwidth=0)
        style.map('Primary.TButton',
                background=[('active', '#2980b9')])
        
        style.configure('Secondary.TButton',
                      font=('Segoe UI', 10),
                      background='#95a5a6',
                      foreground='white',
                      padding=button_padding)
        style.map('Secondary.TButton',
                background=[('active', '#7f8c8d')])

    def setup_ui(self):
        self.auth_container = ttk.Frame(self)
        self.auth_container.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

    def show_login_frame(self):
        if self.current_frame:
            self.current_frame.destroy()

        self.login_frame = ttk.Frame(self.auth_container)
        self.login_frame.pack(expand=True, fill=tk.BOTH)
        self.current_frame = self.login_frame

        # Title
        ttk.Label(self.login_frame, 
        text="SMART CANTEEN LOGIN", 
        style='Title.TLabel').pack(pady=(60, 10))  
        # Form container
        form_frame = ttk.Frame(self.login_frame)
        form_frame.pack(expand=True)

        # Username field
        ttk.Label(form_frame, text="Username:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.username_entry = ttk.Entry(form_frame, font=('Arial', 12))  # Slightly larger font
        self.username_entry.grid(row=0, column=1, pady=5, padx=(10, 0), ipady=5, sticky='ew')
        form_frame.grid_columnconfigure(1, weight=1)  # Center the fields

        # Password field
        ttk.Label(form_frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.password_entry = ttk.Entry(form_frame, show="•", font=('Arial', 12))  # Slightly larger font
        self.password_entry.grid(row=1, column=1, pady=5, padx=(10, 0), ipady=5, sticky='ew')

        # Login button
        self.login_btn = ttk.Button(
            self.login_frame,
            text="Login",
            command=self.login,
            style='Primary.TButton'
        )
        self.login_btn.pack(pady=20, ipadx=20)

        # Divider
        ttk.Label(self.login_frame, 
                 text="Don't have an account?", 
                 font=('Segoe UI', 9)).pack()

        # Register button
        register_btn = ttk.Button(
            self.login_frame,
            text="Create New Account",
            command=self.show_registration_frame,
            style='Secondary.TButton'
        )
        register_btn.pack(pady=10, ipadx=10)

        form_frame.columnconfigure(1, weight=1)
        self.username_entry.focus()

    def show_registration_frame(self):
        if self.current_frame:
            self.current_frame.destroy()

        self.registration_page = RegistrationPage(
            self.auth_container,
            self.on_registration_success_callback,
            self.show_login_frame
        )
        self.registration_page.frame.pack(expand=True, fill=tk.BOTH)
        self.current_frame = self.registration_page.frame

    def on_registration_success_callback(self):
        self.show_login_frame()
        if self.password_entry and self.password_entry.winfo_exists():
            self.password_entry.delete(0, tk.END)

    def login(self):
        if not self.login_btn or not self.login_btn.winfo_exists():
            return

        username = self.username_entry.get().strip() if self.username_entry else ""
        password = self.password_entry.get() if self.password_entry else ""

        if not username or not password:
            messagebox.showerror("Login Error", "Please enter both username and password")
            return

        # Store original state
        original_text = self.login_btn['text']
        self.login_btn.config(state=tk.DISABLED, text="Logging in...")
        self.update_idletasks()

        try:
            query = "SELECT id, username, full_name, role, password, is_active FROM users WHERE username = %s"
            user_data = self.db.execute_query(query, (username,), fetch=True)

            if user_data:
                user = user_data[0]
                if not verify_password(user['password'], password):
                    messagebox.showerror("Login Failed", "Invalid username or password.")
                elif not user['is_active']:
                    messagebox.showerror("Login Failed", "Your account is inactive. Contact support.")
                else:
                    messagebox.showinfo("Login Success", f"Welcome, {user['full_name']} ({user['role'].capitalize()})!")
                    self.master.on_login_success(user)
                    return
            else:
                messagebox.showerror("Login Failed", "Invalid username or password.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
        finally:
            if self.login_btn and self.login_btn.winfo_exists():
                self.login_btn.config(state=tk.NORMAL, text=original_text)