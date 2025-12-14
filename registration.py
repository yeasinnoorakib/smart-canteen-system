import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
from utils import hash_password 
from config import ROLES 

class RegistrationPage:
    def __init__(self, parent, on_registration_success, on_go_back):
        """
        Initializes the RegistrationPage.

        Args:
            parent: The Tkinter parent widget (e.g., a frame or root window).
            on_registration_success: A callback function to execute upon successful registration.
            on_go_back: A callback function to return to the previous view (e.g., login).
        """
        self.parent = parent
        self.on_registration_success = on_registration_success
        self.on_go_back = on_go_back
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent, padding="20") # Create the main frame for this page
        self.setup_ui()

    def setup_ui(self):
        """Sets up the graphical user interface for the registration page."""
        # Title
        ttk.Label(self.frame, text="New User Registration", style='Title.TLabel').grid(row=0, column=0, columnspan=2, pady=20)

        # Username
        ttk.Label(self.frame, text="Username:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.username_entry = ttk.Entry(self.frame)
        self.username_entry.grid(row=1, column=1, sticky=tk.EW, pady=5)

        # Password
        ttk.Label(self.frame, text="Password:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.password_entry = ttk.Entry(self.frame, show="*")
        self.password_entry.grid(row=2, column=1, sticky=tk.EW, pady=5)

        # Confirm Password
        ttk.Label(self.frame, text="Confirm Password:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.confirm_password_entry = ttk.Entry(self.frame, show="*")
        self.confirm_password_entry.grid(row=3, column=1, sticky=tk.EW, pady=5)

        # Full Name
        ttk.Label(self.frame, text="Full Name:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.full_name_entry = ttk.Entry(self.frame)
        self.full_name_entry.grid(row=4, column=1, sticky=tk.EW, pady=5)

        # Email
        ttk.Label(self.frame, text="Email:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.email_entry = ttk.Entry(self.frame)
        self.email_entry.grid(row=5, column=1, sticky=tk.EW, pady=5)

        # Phone (Optional)
        ttk.Label(self.frame, text="Phone (Optional):").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.phone_entry = ttk.Entry(self.frame)
        self.phone_entry.grid(row=6, column=1, sticky=tk.EW, pady=5)

        # Register button
        register_btn = ttk.Button(self.frame, text="Register Account", command=self.register_user, style='Register.TButton')
        register_btn.grid(row=7, column=0, columnspan=2, pady=15, ipadx=10, ipady=5)

        # Go back to login button
        back_btn = ttk.Button(self.frame, text="Back to Login", command=self.on_go_back, style='Back.TButton')
        back_btn.grid(row=8, column=0, columnspan=2, pady=5)

        # Configure grid weights for responsiveness
        self.frame.columnconfigure(1, weight=1)

    def register_user(self):
        """Handles the user registration process."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        full_name = self.full_name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip() 

        if not (username and password and confirm_password and full_name and email):
            messagebox.showerror("Registration Error", "Please fill in all required fields (Username, Password, Full Name, Email).")
            return

        if password != confirm_password:
            messagebox.showerror("Registration Error", "Passwords do not match. Please re-enter.")
            return

        # Basic email format validation
        if "@" not in email or "." not in email.split("@")[-1]:
            messagebox.showerror("Registration Error", "Please enter a valid email address.")
            return

    
        existing_user_query = "SELECT id FROM users WHERE username = %s OR email = %s"
        existing_user = self.db.execute_query(existing_user_query, (username, email), fetch=True)
        if existing_user:
            messagebox.showerror("Registration Error", "Username or Email already exists. Please choose a different one.")
            return

        
        hashed_password = hash_password(password)

        
        query = """
        INSERT INTO users (username, password, full_name, role, email, phone, is_active)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        params = (username, hashed_password, full_name, 'customer', email, phone if phone else None, True)

        success = self.db.execute_query(query, params)

        if success:
            messagebox.showinfo("Registration Success", "Account created successfully! You can now log in.")

            self.username_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            self.confirm_password_entry.delete(0, tk.END)
            self.full_name_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
            self.phone_entry.delete(0, tk.END)
            self.on_registration_success() 
        else:
            messagebox.showerror("Registration Error", "Failed to create account. Please try again.")