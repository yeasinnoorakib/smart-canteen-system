import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from database import DatabaseManager
from PIL import Image, ImageTk
import requests
from io import BytesIO
import csv

class MenuManager:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent)
        self.search_var = tk.StringVar()
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        search_frame = ttk.Frame(self.frame)
        search_frame.pack(fill=tk.X, pady=(10, 0), padx=10)
        ttk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(search_frame, text="Search", command=self.load_data).pack(side=tk.LEFT)
        ttk.Button(search_frame, text="Export CSV", command=self.export_csv).pack(side=tk.RIGHT)

        columns = ("id", "name", "price", "category", "is_available")
        self.tree = ttk.Treeview(self.frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=120, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(10, 0), padx=10)

        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(fill=tk.X, pady=10, padx=10)
        ttk.Button(btn_frame, text="Add Menu Item", command=self.add_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Edit Menu Item", command=self.edit_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete Menu Item", command=self.delete_item).pack(side=tk.LEFT, padx=5)

        style = ttk.Style()
        style.configure("Treeview", rowheight=25)
        style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"))
        self.tree.tag_configure('evenrow', background='white')

    def load_data(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        query = "SELECT id, name, price, category, is_available FROM menu_items"
        all_items = self.db.execute_query(query, fetch=True)

        keyword = self.search_var.get().strip().lower()
        filtered = [item for item in all_items if keyword in item['name'].lower() or keyword in item['category'].lower()] if keyword else all_items

        for i, item in enumerate(filtered):
            tag = 'evenrow' if i % 2 == 0 else ''
            self.tree.insert("", tk.END, values=(
                item['id'], item['name'], f"${item['price']:,.2f}", item['category'], "Yes" if item['is_available'] else "No"
            ), tags=(tag,))

    def add_item(self):
        self._open_menu_item_form("Add Menu Item")

    def edit_item(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Select Item", "Please select a menu item to edit.")
            return
        values = self.tree.item(selected[0], "values")
        self._open_menu_item_form("Edit Menu Item", values)

    def delete_item(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Select Item", "Please select a menu item to delete.")
            return
        item_id = self.tree.item(selected[0], "values")[0]
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?"):
            query = "DELETE FROM menu_items WHERE id = %s"
            success = self.db.execute_query(query, (item_id,))
            if success:
                messagebox.showinfo("Success", "Item deleted!")
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete item.")

    def export_csv(self):
        filename = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if not filename:
            return

        query = "SELECT id, name, price, category, description, image_url, is_available FROM menu_items"
        data = self.db.execute_query(query, fetch=True)

        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["ID", "Name", "Price", "Category", "Description", "Image URL", "Available"])
                for row in data:
                    writer.writerow([
                        row['id'], row['name'], row['price'], row['category'],
                        row.get('description', ''), row.get('image_url', ''),
                        "Yes" if row['is_available'] else "No"
                    ])
            messagebox.showinfo("Exported", f"Menu items exported to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Failed", str(e))

    def _open_menu_item_form(self, title, item_values=None):
        popup = tk.Toplevel(self.frame)
        popup.title(title)
        popup.geometry("450x550")
        popup.resizable(False, False)

        name_var = tk.StringVar()
        price_var = tk.StringVar()
        category_var = tk.StringVar()
        description_var = tk.StringVar()
        image_url_var = tk.StringVar()
        availability_var = tk.BooleanVar(value=True)

        if item_values:
            item_id = item_values[0]
            query = "SELECT * FROM menu_items WHERE id = %s"
            result = self.db.execute_query(query, (item_id,), fetch=True)
            if result:
                row = result[0]
                name_var.set(row['name'])
                price_var.set(str(row['price']))
                category_var.set(row['category'])
                description_var.set(row.get('description') or "")
                image_url_var.set(row.get('image_url') or "")
                availability_var.set(bool(row['is_available']))

        ttk.Label(popup, text="Name:").pack(pady=5)
        ttk.Entry(popup, textvariable=name_var).pack(pady=5)

        ttk.Label(popup, text="Price:").pack(pady=5)
        ttk.Entry(popup, textvariable=price_var).pack(pady=5)

        ttk.Label(popup, text="Category:").pack(pady=5)
        ttk.Entry(popup, textvariable=category_var).pack(pady=5)

        ttk.Label(popup, text="Description:").pack(pady=5)
        ttk.Entry(popup, textvariable=description_var).pack(pady=5)

        ttk.Label(popup, text="Image URL:").pack(pady=5)
        ttk.Entry(popup, textvariable=image_url_var).pack(pady=5)

        ttk.Checkbutton(popup, text="Available", variable=availability_var).pack(pady=10)

        image_label = ttk.Label(popup)
        image_label.pack(pady=5)

        def load_image_preview():
            try:
                url = image_url_var.get().strip()
                if url:
                    response = requests.get(url)
                    img_data = Image.open(BytesIO(response.content))
                    img_data.thumbnail((100, 100))
                    img = ImageTk.PhotoImage(img_data)
                    image_label.img = img
                    image_label.configure(image=img)
            except Exception:
                image_label.configure(text="Image preview failed", image="")

        ttk.Button(popup, text="Preview Image", command=load_image_preview).pack()

        def save():
            try:
                name = name_var.get().strip()
                price = float(price_var.get().replace("$", "").replace(",", ""))
                category = category_var.get().strip()
                description = description_var.get().strip()
                image_url = image_url_var.get().strip()
                available = availability_var.get()
                if not name or not category or price < 0:
                    raise ValueError("Invalid input.")

                if item_values:
                    query = """UPDATE menu_items SET name=%s, price=%s, category=%s, description=%s, image_url=%s, is_available=%s WHERE id=%s"""
                    values = (name, price, category, description, image_url, available, item_id)
                else:
                    query = """INSERT INTO menu_items (name, price, category, description, image_url, is_available) VALUES (%s, %s, %s, %s, %s, %s)"""
                    values = (name, price, category, description, image_url, available)

                success = self.db.execute_query(query, values)
                if success:
                    messagebox.showinfo("Success", f"Item {'updated' if item_values else 'added'} successfully!")
                    popup.destroy()
                    self.load_data()
                else:
                    raise Exception("Database error.")
            except Exception as e:
                messagebox.showerror("Error", str(e))

        ttk.Button(popup, text="Save", command=save).pack(pady=10)
