from tkinter import ttk, messagebox
from database import DatabaseManager
from datetime import datetime
import tkinter as tk


class StaffDashboard(ttk.Frame):  
    def __init__(self, master, user):
        super().__init__(master)
        self.master = master
        self.user = user
        self.build_ui()

    def build_ui(self):
        ttk.Label(self, text=f"Welcome, {self.user['username']} (Staff)", font=('Arial', 18)).pack(pady=20)
        ttk.Label(self, text="Staff dashboard is under construction.", font=('Arial', 14), foreground='gray').pack()

class StaffManager:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent)
        self.setup_ui()

    def setup_ui(self):
        ttk.Label(self.frame, text="Active Staff Members", font=('Arial', 16, 'bold')).pack(pady=(10, 5))

        tree_frame = ttk.Frame(self.frame, padding=10)
        tree_frame.pack(expand=True, fill=tk.BOTH)

        self.staff_tree = ttk.Treeview(tree_frame, columns=(
            "id", "name", "role", "phone", "email", "gender", "salary", "hire_date", "is_active"
        ), show="headings")

        headings = {
            "id": "ID", "name": "Name", "role": "Role", "phone": "Phone", "email": "Email",
            "gender": "Gender", "salary": "Salary", "hire_date": "Hire Date", "is_active": "Active"
        }

        for col, text in headings.items():
            self.staff_tree.heading(col, text=text)

        col_widths = {
            "id": 50, "name": 150, "role": 100, "phone": 120,
            "email": 180, "gender": 80, "salary": 100, "hire_date": 100, "is_active": 80
        }

        for col, width in col_widths.items():
            self.staff_tree.column(col, width=width)

        self.staff_tree.pack(expand=True, fill=tk.BOTH)

        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(fill=tk.X, pady=5, padx=10)

        record_sale_btn = ttk.Button(btn_frame, text="Record Sale", command=self.record_sale_popup)
        record_sale_btn.pack(side=tk.LEFT, padx=5, pady=5)

    def load_data(self):
        query = """
        SELECT id, name, role, phone, email, gender, salary, hire_date, is_active
        FROM staff
        WHERE is_active = 1
        ORDER BY name
        """
        staff_members = self.db.execute_query(query, fetch=True)
        print(f"Staff loaded: {len(staff_members)} records")

        self.staff_tree.delete(*self.staff_tree.get_children())

        if staff_members:
            for staff in staff_members:
                hire_date_str = staff['hire_date'].strftime("%Y-%m-%d") if staff['hire_date'] else ""
                self.staff_tree.insert("", tk.END, values=(
                    staff['id'],
                    staff['name'],
                    staff['role'],
                    staff['phone'],
                    staff['email'],
                    staff['gender'],
                    f"${staff['salary']:,.2f}" if staff['salary'] else "",
                    hire_date_str,
                    "Yes" if staff['is_active'] else "No"
                ))
        else:
            messagebox.showinfo("Info", "No active staff found.")

    def record_sale_popup(self):
        selected = self.staff_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a staff member first.")
            return

        staff_item = self.staff_tree.item(selected[0], 'values')
        staff_id = staff_item[0]
        staff_name = staff_item[1]

        popup = tk.Toplevel(self.frame)
        popup.title(f"Record Sale for {staff_name}")
        popup.geometry("300x200")
        popup.resizable(False, False)

        ttk.Label(popup, text="Sale Amount ($):").pack(pady=(15, 5))
        amount_var = tk.StringVar()
        ttk.Entry(popup, textvariable=amount_var).pack(pady=5)

        ttk.Label(popup, text="Sale Date (YYYY-MM-DD):").pack(pady=(10, 5))
        date_var = tk.StringVar(value=datetime.today().strftime('%Y-%m-%d'))
        ttk.Entry(popup, textvariable=date_var).pack(pady=5)

        def save_sale():
            try:
                amount_str = amount_var.get().strip()
                if not amount_str:
                    raise ValueError("Sale amount cannot be empty.")
                amount = float(amount_str.replace('$', '').replace(',', ''))
                if amount <= 0:
                    raise ValueError("Sale amount must be greater than 0.")
                sale_date = datetime.strptime(date_var.get(), '%Y-%m-%d').date()
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {e}")
                return

            query = "INSERT INTO staff_sales (staff_id, sale_amount, sale_date) VALUES (%s, %s, %s)"
            success = self.db.execute_query(query, (staff_id, amount, sale_date))

            if success:
                messagebox.showinfo("Success", "Sale recorded successfully.")
                popup.destroy()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to record sale.")

        ttk.Button(popup, text="Save", command=save_sale).pack(pady=(15, 10))
