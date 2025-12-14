import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
from datetime import datetime

class NotificationSystem:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent)
        self.setup_ui()
        
    def setup_ui(self):
        main_frame = ttk.Frame(self.frame)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        
        ttk.Label(main_frame, text="Notification System", font=('Arial', 16, 'bold')).pack(pady=10)
        
        container = ttk.Frame(main_frame)
        container.pack(expand=True, fill=tk.BOTH)
        
        # Left column - Notifications
        left_frame = ttk.Frame(container)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        ttk.Label(left_frame, text="Recent Notifications", font=('Arial', 12, 'bold')).pack(pady=5)
        
        columns = ("id", "type", "message", "timestamp", "is_read")
        self.notif_tree = ttk.Treeview(left_frame, columns=columns, show="headings", height=10)
        
        self.notif_tree.heading("id", text="ID")
        self.notif_tree.heading("type", text="Type")
        self.notif_tree.heading("message", text="Message")
        self.notif_tree.heading("timestamp", text="Timestamp")
        self.notif_tree.heading("is_read", text="Read")
        
        self.notif_tree.column("id", width=50, anchor=tk.CENTER)
        self.notif_tree.column("type", width=100)
        self.notif_tree.column("message", width=250)
        self.notif_tree.column("timestamp", width=120)
        self.notif_tree.column("is_read", width=60, anchor=tk.CENTER)
        
        self.notif_tree.pack(expand=True, fill=tk.BOTH)
        
        notif_btn_frame = ttk.Frame(left_frame)
        notif_btn_frame.pack(fill=tk.X, pady=5)
        
        view_btn = ttk.Button(notif_btn_frame, text="View", command=self.view_notification)
        view_btn.pack(side=tk.LEFT, padx=2)
        
        mark_read_btn = ttk.Button(notif_btn_frame, text="Mark as Read", command=self.mark_as_read)
        mark_read_btn.pack(side=tk.LEFT, padx=2)
        
        delete_btn = ttk.Button(notif_btn_frame, text="Delete", command=self.delete_notification)
        delete_btn.pack(side=tk.LEFT, padx=2)
        
        refresh_btn = ttk.Button(notif_btn_frame, text="Refresh", command=self.load_notifications)
        refresh_btn.pack(side=tk.RIGHT, padx=2)
        
        # Right column - Create notification
        right_frame = ttk.Frame(container)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=5)
        
        ttk.Label(right_frame, text="Create Notification", font=('Arial', 12, 'bold')).pack(pady=5)
        
        form_frame = ttk.Frame(right_frame)
        form_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(form_frame, text="Type:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.notif_type = ttk.Combobox(form_frame, values=["Info", "Warning", "Alert", "Stock"])
        self.notif_type.grid(row=0, column=1, sticky=tk.EW, pady=2)
        
        ttk.Label(form_frame, text="Recipient:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.notif_recipient = ttk.Combobox(form_frame)
        self.notif_recipient.grid(row=1, column=1, sticky=tk.EW, pady=2)
        
        ttk.Label(form_frame, text="Message:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.notif_message = tk.Text(form_frame, height=5, width=30)
        self.notif_message.grid(row=2, column=1, sticky=tk.EW, pady=2)
        
        form_frame.columnconfigure(1, weight=1)
        
        self.load_recipients()
        self.load_notifications()
    
    def load_recipients(self):
        query = "SELECT id, username FROM users WHERE role = 'staff' AND is_active = 1"
        staff = self.db.execute_query(query, fetch=True)
        
        if staff:
            self.notif_recipient['values'] = [f"{s['username']} (ID:{s['id']})" for s in staff]
    
    def load_notifications(self):
        query = """
        SELECT n.id, n.type, n.message, n.created_at, n.is_read, u.username as recipient
        FROM notifications n
        LEFT JOIN users u ON n.recipient_id = u.id
        ORDER BY n.created_at DESC
        LIMIT 50
        """
        notifications = self.db.execute_query(query, fetch=True)
        
        self.notif_tree.delete(*self.notif_tree.get_children())
        
        for notif in notifications:
            recipient = notif['recipient'] if notif['recipient'] else "All Staff"
            self.notif_tree.insert("", tk.END, values=(
                notif['id'],
                notif['type'],
                notif['message'][:50] + ("..." if len(notif['message']) > 50 else ""),
                notif['created_at'].strftime("%Y-%m-%d %H:%M"),
                "Yes" if notif['is_read'] else "No"
            ))
    
    def view_notification(self):
        selected = self.notif_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a notification")
            return
        
        item = self.notif_tree.item(selected[0], 'values')
        notif_id = item[0]
        
        query = """
        SELECT n.*, u.username as recipient
        FROM notifications n
        LEFT JOIN users u ON n.recipient_id = u.id
        WHERE n.id = %s
        """
        notif = self.db.execute_query(query, (notif_id,), fetch=True)[0]
        
        dialog = tk.Toplevel(self.frame)
        dialog.title(f"Notification Details - ID: {notif_id}")
        dialog.resizable(False, False)
        
        ttk.Label(dialog, text=f"Type: {notif['type']}", font=('Arial', 11)).pack(anchor=tk.W, padx=10, pady=5)
        
        recipient = notif['recipient'] if notif['recipient'] else "All Staff"
        ttk.Label(dialog, text=f"Recipient: {recipient}", font=('Arial', 11)).pack(anchor=tk.W, padx=10, pady=5)
        
        ttk.Label(dialog, text=f"Date: {notif['created_at'].strftime('%Y-%m-%d %H:%M:%S')}", 
                 font=('Arial', 11)).pack(anchor=tk.W, padx=10, pady=5)
        
        ttk.Label(dialog, text="Message:", font=('Arial', 11, 'bold')).pack(anchor=tk.W, padx=10, pady=5)
        
        message_frame = ttk.Frame(dialog)
        message_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        message_text = tk.Text(message_frame, wrap=tk.WORD, height=10, width=50)
        message_text.insert(tk.END, notif['message'])
        message_text.config(state=tk.DISABLED)
        message_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(message_frame, orient=tk.VERTICAL, command=message_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        message_text['yscrollcommand'] = scrollbar.set
        
        if not notif['is_read']:
            query = "UPDATE notifications SET is_read = 1 WHERE id = %s"
            self.db.execute_query(query, (notif_id,))
            self.load_notifications()
    
    def mark_as_read(self):
        selected = self.notif_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a notification")
            return
        
        item = self.notif_tree.item(selected[0], 'values')
        notif_id = item[0]
        
        if item[4] == "Yes":
            messagebox.showinfo("Info", "Notification is already marked as read")
            return
        
        query = "UPDATE notifications SET is_read = 1 WHERE id = %s"
        success = self.db.execute_query(query, (notif_id,))
        
        if success:
            messagebox.showinfo("Success", "Notification marked as read")
            self.load_notifications()
        else:
            messagebox.showerror("Error", "Failed to update notification")
    
    def delete_notification(self):
        selected = self.notif_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a notification")
            return
        
        if not messagebox.askyesno("Confirm", "Are you sure you want to delete this notification?"):
            return
        
        item = self.notif_tree.item(selected[0], 'values')
        notif_id = item[0]
        
        query = "DELETE FROM notifications WHERE id = %s"
        success = self.db.execute_query(query, (notif_id,))
        
        if success:
            messagebox.showinfo("Success", "Notification deleted successfully")
            self.load_notifications()
        else:
            messagebox.showerror("Error", "Failed to delete notification")
    
    def send_notification(self):
        notif_type = self.notif_type.get()
        recipient = self.notif_recipient.get()
        message = self.notif_message.get("1.0", tk.END).strip()
        
        if not notif_type or not message:
            messagebox.showerror("Error", "Type and message are required")
            return
        
        recipient_id = None
        if recipient:
            try:
                recipient_id = int(recipient.split("(ID:")[1].rstrip(")"))
            except Exception:
                messagebox.showerror("Error", "Invalid recipient format")
                return
        
        query = """
        INSERT INTO notifications (type, recipient_id, message, created_at, is_read)
        VALUES (%s, %s, %s, NOW(), 0)
        """
        success = self.db.execute_query(query, (notif_type, recipient_id, message))
        
        if success:
            messagebox.showinfo("Success", "Notification sent successfully")
            self.notif_message.delete("1.0", tk.END)
            self.load_notifications()
        else:
            messagebox.showerror("Error", "Failed to send notification")
