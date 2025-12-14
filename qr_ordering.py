import tkinter as tk
from tkinter import ttk, messagebox
import qrcode
from io import BytesIO
from PIL import Image, ImageTk
from database import DatabaseManager
import os
import random
import string

class QRSystemManager:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent)
        self.setup_ui()
        
    def setup_ui(self):
        
        main_frame = ttk.Frame(self.frame)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        
       
        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        ttk.Label(left_frame, text="Generate QR Codes", font=('Arial', 14, 'bold')).pack(pady=10)
        
        
        ttk.Label(left_frame, text="Select Table:").pack(anchor=tk.W)
        self.table_var = tk.StringVar()
        tables = [f"Table {i}" for i in range(1, 21)]
        self.table_dropdown = ttk.Combobox(left_frame, textvariable=self.table_var, values=tables)
        self.table_dropdown.pack(fill=tk.X, pady=5)
        
        
        generate_btn = ttk.Button(left_frame, text="Generate QR Code", command=self.generate_qr)
        generate_btn.pack(pady=10)
        
        
        self.qr_image_label = ttk.Label(left_frame)
        self.qr_image_label.pack(pady=10)
        
        
        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH, padx=10)
        
        ttk.Label(right_frame, text="Active QR Codes", font=('Arial', 14, 'bold')).pack(pady=10)
        
        
        columns = ("id", "table_number", "qr_code", "generated_at", "is_active")
        self.tree = ttk.Treeview(right_frame, columns=columns, show="headings", height=15)
        
        self.tree.heading("id", text="ID")
        self.tree.heading("table_number", text="Table")
        self.tree.heading("qr_code", text="QR Code")
        self.tree.heading("generated_at", text="Generated At")
        self.tree.heading("is_active", text="Active")
        
        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("table_number", width=80, anchor=tk.CENTER)
        self.tree.column("qr_code", width=150)
        self.tree.column("generated_at", width=120)
        self.tree.column("is_active", width=60, anchor=tk.CENTER)
        
        self.tree.pack(expand=True, fill=tk.BOTH)
        
        
        btn_frame = ttk.Frame(right_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        refresh_btn = ttk.Button(btn_frame, text="Refresh", command=self.load_data)
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        deactivate_btn = ttk.Button(btn_frame, text="Deactivate", command=self.deactivate_qr)
        deactivate_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = ttk.Button(btn_frame, text="Delete", command=self.delete_qr)
        delete_btn.pack(side=tk.LEFT, padx=5)
        
    def generate_qr(self):
        table_number = self.table_var.get()
        if not table_number:
            messagebox.showerror("Error", "Please select a table number")
            return
        
        
        qr_data = f"SMART_CANTEEN:{table_number}:{self.generate_random_string(8)}"
        
       
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save to BytesIO
        img_bytes = BytesIO()
        img.save(img_bytes, format="PNG")
        img_bytes.seek(0)
        
        # Display in UI
        pil_img = Image.open(img_bytes)
        tk_img = ImageTk.PhotoImage(pil_img)
        self.qr_image_label.config(image=tk_img)
        self.qr_image_label.image = tk_img
        
        # Save to database
        query = """
        INSERT INTO qr_codes (table_number, qr_code_data, is_active)
        VALUES (%s, %s, 1)
        """
        success = self.db.execute_query(query, (table_number, qr_data))
        
        if success:
            messagebox.showinfo("Success", f"QR code for {table_number} generated successfully")
            self.load_data()
        
        
        if not os.path.exists("assets/qr_codes"):
            os.makedirs("assets/qr_codes")
        
        img.save(f"assets/qr_codes/{table_number}_{qr_data[-8:]}.png")
    
    def generate_random_string(self, length):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
    
    def load_data(self):
        query = "SELECT * FROM qr_codes ORDER BY generated_at DESC"
        qr_codes = self.db.execute_query(query, fetch=True)
        
        self.tree.delete(*self.tree.get_children())
        
        for qr in qr_codes:
            self.tree.insert("", tk.END, values=(
                qr['id'],
                qr['table_number'],
                qr['qr_code_data'][-12:],  
                qr['generated_at'].strftime("%Y-%m-%d %H:%M"),
                "Yes" if qr['is_active'] else "No"
            ))
    
    def deactivate_qr(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select a QR code to deactivate")
            return
        
        item_data = self.tree.item(selected_item[0], 'values')
        qr_id = item_data[0]
        
        query = "UPDATE qr_codes SET is_active = 0 WHERE id = %s"
        success = self.db.execute_query(query, (qr_id,))
        
        if success:
            messagebox.showinfo("Success", "QR code deactivated successfully")
            self.load_data()
    
    def delete_qr(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select a QR code to delete")
            return
        
        if not messagebox.askyesno("Confirm", "Are you sure you want to delete this QR code?"):
            return
        
        item_data = self.tree.item(selected_item[0], 'values')
        qr_id = item_data[0]
        
        query = "DELETE FROM qr_codes WHERE id = %s"
        success = self.db.execute_query(query, (qr_id,))
        
        if success:
            messagebox.showinfo("Success", "QR code deleted successfully")
            self.load_data()