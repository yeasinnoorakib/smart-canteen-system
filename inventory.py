import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager

class InventoryManager:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent)
        self.setup_ui()
        
    def setup_ui(self):
        # Main container
        main_frame = ttk.Frame(self.frame)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        
        # Title
        ttk.Label(main_frame, text="Inventory Management", font=('Arial', 16, 'bold')).pack(pady=10)
        
        # Search and filter frame
        filter_frame = ttk.Frame(main_frame)
        filter_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(filter_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_entry = ttk.Entry(filter_frame)
        self.search_entry.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        
        search_btn = ttk.Button(filter_frame, text="Search", command=self.load_data)
        search_btn.pack(side=tk.LEFT, padx=5)
        
        # Treeview for inventory items
        columns = ("id", "name", "category", "quantity", "unit", "min_quantity", "price", "supplier")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=15)
        
        # Configure columns
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Item Name")
        self.tree.heading("category", text="Category")
        self.tree.heading("quantity", text="Quantity")
        self.tree.heading("unit", text="Unit")
        self.tree.heading("min_quantity", text="Min Qty")
        self.tree.heading("price", text="Price")
        self.tree.heading("supplier", text="Supplier")
        
        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("name", width=150)
        self.tree.column("category", width=100)
        self.tree.column("quantity", width=80, anchor=tk.CENTER)
        self.tree.column("unit", width=60, anchor=tk.CENTER)
        self.tree.column("min_quantity", width=80, anchor=tk.CENTER)
        self.tree.column("price", width=80, anchor=tk.CENTER)
        self.tree.column("supplier", width=150)
        
        self.tree.pack(expand=True, fill=tk.BOTH)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Action buttons frame
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        add_btn = ttk.Button(btn_frame, text="Add Item", command=self.show_add_dialog)
        add_btn.pack(side=tk.LEFT, padx=5)
        
        edit_btn = ttk.Button(btn_frame, text="Edit Item", command=self.show_edit_dialog)
        edit_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = ttk.Button(btn_frame, text="Delete Item", command=self.delete_item)
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = ttk.Button(btn_frame, text="Refresh", command=self.load_data)
        refresh_btn.pack(side=tk.RIGHT, padx=5)
        
        # Low stock warning label
        self.low_stock_label = ttk.Label(main_frame, text="", foreground="red")
        self.low_stock_label.pack()
        
        
        self.load_data()
    
    def load_data(self):
        search_term = self.search_entry.get()
        
        if search_term:
            query = """
            SELECT * FROM inventory 
            WHERE name LIKE %s OR category LIKE %s OR supplier LIKE %s
            ORDER BY name
            """
            params = (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%")
        else:
            query = "SELECT * FROM inventory ORDER BY name"
            params = None
        
        items = self.db.execute_query(query, params, fetch=True)
        
        self.tree.delete(*self.tree.get_children())
        
        low_stock_count = 0
        
        for item in items:
            if item['quantity'] < item['min_quantity']:
                low_stock_count += 1
                self.tree.insert("", tk.END, values=(
                    item['id'],
                    item['name'],
                    item['category'],
                    item['quantity'],
                    item['unit'],
                    item['min_quantity'],
                    f"${item['price']:.2f}",
                    item['supplier']
                ), tags=('low_stock',))
            else:
                self.tree.insert("", tk.END, values=(
                    item['id'],
                    item['name'],
                    item['category'],
                    item['quantity'],
                    item['unit'],
                    item['min_quantity'],
                    f"${item['price']:.2f}",
                    item['supplier']
                ))
        
        # Configure tag for low stock items
        self.tree.tag_configure('low_stock', background='#FFCDD2')
        
        # Update low stock warning
        if low_stock_count > 0:
            self.low_stock_label.config(text=f"Warning: {low_stock_count} items are below minimum quantity!")
        else:
            self.low_stock_label.config(text="")
    
    def show_add_dialog(self):
        dialog = tk.Toplevel(self.frame)
        dialog.title("Add New Inventory Item")
        dialog.resizable(False, False)
        
        
        fields = [
            ("Name:", "name"),
            ("Category:", "category"),
            ("Quantity:", "quantity"),
            ("Unit:", "unit"),
            ("Min Quantity:", "min_quantity"),
            ("Price:", "price"),
            ("Supplier:", "supplier")
        ]
        
        self.entry_vars = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            ttk.Label(dialog, text=label_text).grid(row=i, column=0, padx=5, pady=5, sticky=tk.E)
            self.entry_vars[field_name] = tk.StringVar()
            ttk.Entry(dialog, textvariable=self.entry_vars[field_name]).grid(
                row=i, column=1, padx=5, pady=5, sticky=tk.EW)
        
        # Buttons
        btn_frame = ttk.Frame(dialog)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=10)
        
        save_btn = ttk.Button(btn_frame, text="Save", command=lambda: self.save_item(dialog))
        save_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = ttk.Button(btn_frame, text="Cancel", command=dialog.destroy)
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
        # Configure grid
        dialog.columnconfigure(1, weight=1)
    
    def show_edit_dialog(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select an item to edit")
            return
        
        item_data = self.tree.item(selected_item[0], 'values')
        item_id = item_data[0]
        
        
        query = "SELECT * FROM inventory WHERE id = %s"
        item = self.db.execute_query(query, (item_id,), fetch=True)[0]
        
        dialog = tk.Toplevel(self.frame)
        dialog.title("Edit Inventory Item")
        dialog.resizable(False, False)
        
        
        fields = [
            ("Name:", "name"),
            ("Category:", "category"),
            ("Quantity:", "quantity"),
            ("Unit:", "unit"),
            ("Min Quantity:", "min_quantity"),
            ("Price:", "price"),
            ("Supplier:", "supplier")
        ]
        
        self.entry_vars = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            ttk.Label(dialog, text=label_text).grid(row=i, column=0, padx=5, pady=5, sticky=tk.E)
            self.entry_vars[field_name] = tk.StringVar(value=str(item[field_name]))
            ttk.Entry(dialog, textvariable=self.entry_vars[field_name]).grid(
                row=i, column=1, padx=5, pady=5, sticky=tk.EW)
        
        # Buttons
        btn_frame = ttk.Frame(dialog)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=10)
        
        save_btn = ttk.Button(btn_frame, text="Save", command=lambda: self.save_item(dialog, item_id))
        save_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = ttk.Button(btn_frame, text="Cancel", command=dialog.destroy)
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
        # Configure grid
        dialog.columnconfigure(1, weight=1)
    
    def save_item(self, dialog, item_id=None):
        try:
            data = {
                'name': self.entry_vars['name'].get(),
                'category': self.entry_vars['category'].get(),
                'quantity': float(self.entry_vars['quantity'].get()),
                'unit': self.entry_vars['unit'].get(),
                'min_quantity': float(self.entry_vars['min_quantity'].get()),
                'price': float(self.entry_vars['price'].get()),
                'supplier': self.entry_vars['supplier'].get()
            }
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for quantity, min quantity, and price")
            return
        
        if not data['name']:
            messagebox.showerror("Error", "Item name is required")
            return
        
        if item_id:
            
            query = """
            UPDATE inventory 
            SET name = %s, category = %s, quantity = %s, unit = %s, 
                min_quantity = %s, price = %s, supplier = %s
            WHERE id = %s
            """
            params = (*data.values(), item_id)
        else:
            
            query = """
            INSERT INTO inventory 
            (name, category, quantity, unit, min_quantity, price, supplier)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = tuple(data.values())
        
        success = self.db.execute_query(query, params)
        
        if success:
            messagebox.showinfo("Success", "Item saved successfully")
            dialog.destroy()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to save item")
    
    def delete_item(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select an item to delete")
            return
        
        if not messagebox.askyesno("Confirm", "Are you sure you want to delete this item?"):
            return
        
        item_data = self.tree.item(selected_item[0], 'values')
        item_id = item_data[0]
        
        query = "DELETE FROM inventory WHERE id = %s"
        success = self.db.execute_query(query, (item_id,))
        
        if success:
            messagebox.showinfo("Success", "Item deleted successfully")
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to delete item")