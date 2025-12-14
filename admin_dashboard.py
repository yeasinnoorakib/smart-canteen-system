import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
from analytics import AnalyticsModule
from inventory import InventoryManager
from notifications import NotificationSystem
from staff_view import StaffManager
from qr_ordering import QRSystemManager

class AdminDashboard(ttk.Frame):
    def __init__(self, master, user):
        super().__init__(master)
        self.master = master
        self.user = user
        self.db = DatabaseManager()

        self.setup_styles()
        self.setup_ui()
        self.load_modules()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure('TFrame', background="#ECF0F1")
        style.configure('Sidebar.TFrame', background="#2C3E50")
        style.configure('Header.TLabel', font=('Segoe UI', 18, 'bold'), background="#ffffff", foreground="#2C3E50")
        style.configure('Dashboard.TLabel', font=('Segoe UI', 14, 'bold'), background="#ECF0F1", foreground="#333")
        style.configure('Nav.TButton',
                        font=('Segoe UI', 11),
                        padding=(12, 8),
                        background="#3498DB",
                        foreground="white",
                        relief="flat")
        style.map('Nav.TButton',
                  background=[('active', '#2980B9')],
                  foreground=[('active', 'white')])

        style.configure('Logout.TButton',
                        font=('Segoe UI', 10, 'bold'),
                        background="#E74C3C",
                        foreground="white",
                        padding=(10, 5))
        style.map('Logout.TButton', background=[('active', '#C0392B')])

        # Style for dashboard stat cards
        
        style.configure('Card.TFrame', background='white', relief='ridge', borderwidth=1)
        style.configure('CardTitle.TLabel', font=('Segoe UI', 10, 'bold'), background='white', foreground='#666')
        style.configure('CardValue.TLabel', font=('Segoe UI', 22, 'bold'), background='white', foreground='#2C3E50')

    def setup_ui(self):
        self.pack(expand=True, fill=tk.BOTH)

        self.sidebar = ttk.Frame(self, width=200, style='Sidebar.TFrame')
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)

        self.main_area = ttk.Frame(self, style='TFrame')
        self.main_area.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

        header = ttk.Frame(self.main_area, height=60, style='TFrame')
        header.pack(fill=tk.X)

        ttk.Label(header, text=f"Welcome {self.user['username']} — Smart Canteen", style='Header.TLabel').pack(side=tk.LEFT, padx=20, pady=10)

        logout_btn = ttk.Button(header, text="Logout", command=self.logout, style='Logout.TButton')
        logout_btn.pack(side=tk.RIGHT, padx=20, pady=10)

        self.create_nav_buttons()

        self.content_frame = ttk.Frame(self.main_area, style='TFrame')
        self.content_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=15)

    def create_nav_buttons(self):
        nav_items = [
            ("Dashboard", self.show_dashboard),
            ("Inventory", self.show_inventory),
            ("Menu Items", self.show_menu_items),
            ("Staff", self.show_staff),
            ("QR System", self.show_qr_system),
            ("Analytics", self.show_analytics),
            ("Notifications", self.show_notifications),
        ]

        for text, command in nav_items:
            btn = ttk.Button(self.sidebar, text=text, command=command, style='Nav.TButton')
            btn.pack(fill=tk.X, padx=10, pady=5)

    def load_modules(self):
        self.analytics_module = AnalyticsModule(self.content_frame)
        self.inventory_manager = InventoryManager(self.content_frame)
        self.notification_system = NotificationSystem(self.content_frame)
        self.staff_manager = StaffManager(self.content_frame)
        self.qr_system_manager = QRSystemManager(self.content_frame)

        try:
            from menu_manager import MenuManager
            self.menu_manager = MenuManager(self.content_frame)
        except ImportError:
            self.menu_manager = None
            print("Warning: menu_manager.py not found.")
            messagebox.showwarning("Missing Module", "menu_manager.py not found.")

        self.hide_all_modules()
        self.show_dashboard()

    def hide_all_modules(self):
        for widget in self.content_frame.winfo_children():
            widget.pack_forget()

    def show_dashboard(self):
        self.hide_all_modules()

        dashboard = ttk.Frame(self.content_frame, style='TFrame')
        dashboard.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

        ttk.Label(dashboard, text="📊 Admin Dashboard Overview", style='Dashboard.TLabel').pack(pady=(0, 20))

        cards_frame = ttk.Frame(dashboard, style='TFrame')
        cards_frame.pack()

        stats = [
            ("🧾 Orders Today", "128"),
            ("📦 Inventory Items", "342"),
            ("💵 Revenue", "$2,540"),
            ("👥 Staff Members", "15")
        ]

        for i, (title, value) in enumerate(stats):
            card = ttk.Frame(cards_frame, style='Card.TFrame', padding=12)
            card.grid(row=i // 2, column=i % 2, padx=20, pady=15, sticky="nsew")

            ttk.Label(card, text=title, style='CardTitle.TLabel').pack(anchor='w')
            ttk.Label(card, text=value, style='CardValue.TLabel').pack(anchor='w', pady=(6, 0))

        for i in range(2):
            cards_frame.columnconfigure(i, weight=1)

    def show_inventory(self):
        self.hide_all_modules()
        self.inventory_manager.frame.pack(expand=True, fill=tk.BOTH)
        self.inventory_manager.load_data()

    def show_menu_items(self):
        self.hide_all_modules()
        if self.menu_manager:
            self.menu_manager.frame.pack(expand=True, fill=tk.BOTH)
            self.menu_manager.load_data()
        else:
            messagebox.showerror("Error", "Menu Manager module not found.")

    def show_staff(self):
        self.hide_all_modules()
        self.staff_manager.frame.pack(expand=True, fill=tk.BOTH)
        self.staff_manager.load_data()

    def show_qr_system(self):
        self.hide_all_modules()
        self.qr_system_manager.frame.pack(expand=True, fill=tk.BOTH)
        self.qr_system_manager.load_data()

    def show_analytics(self):
        self.hide_all_modules()
        self.analytics_module.frame.pack(expand=True, fill=tk.BOTH)
        self.analytics_module.load_data()

    def show_notifications(self):
        self.hide_all_modules()
        self.notification_system.frame.pack(expand=True, fill=tk.BOTH)
        self.notification_system.load_notifications()

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            self.db.close()
            self.master.show_login()
