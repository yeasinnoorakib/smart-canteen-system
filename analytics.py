import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from database import DatabaseManager
from datetime import datetime, timedelta

class AnalyticsModule:
    def __init__(self, parent):
        self.db = DatabaseManager()
        self.frame = ttk.Frame(parent)
        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.frame)
        main_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        ttk.Label(main_frame, text="Sales Analytics", font=('Arial', 16, 'bold')).pack(pady=10)

        period_frame = ttk.Frame(main_frame)
        period_frame.pack(fill=tk.X, pady=10)

        ttk.Label(period_frame, text="Time Period:").pack(side=tk.LEFT, padx=5)

        self.period_var = tk.StringVar(value="7")
        periods = [
            ("Last 7 Days", "7"),
            ("Last 30 Days", "30"),
            ("Last 90 Days", "90"),
            ("This Month", "month"),
            ("This Year", "year"),
            ("Custom", "custom")
        ]

        for text, value in periods:
            rb = ttk.Radiobutton(period_frame, text=text, variable=self.period_var, 
                                value=value, command=self.load_data)
            rb.pack(side=tk.LEFT, padx=5)

        self.custom_frame = ttk.Frame(main_frame)

        ttk.Label(self.custom_frame, text="From:").grid(row=0, column=0, padx=5)
        self.from_date = ttk.Entry(self.custom_frame)
        self.from_date.grid(row=0, column=1, padx=5)

        ttk.Label(self.custom_frame, text="To:").grid(row=0, column=2, padx=5)
        self.to_date = ttk.Entry(self.custom_frame)
        self.to_date.grid(row=0, column=3, padx=5)

        apply_btn = ttk.Button(self.custom_frame, text="Apply", command=self.load_data)
        apply_btn.grid(row=0, column=4, padx=5)

        self.charts_frame = ttk.Frame(main_frame)
        self.charts_frame.pack(expand=True, fill=tk.BOTH)

        self.load_data()

    def load_data(self):
        if self.period_var.get() == "custom":
            self.custom_frame.pack(fill=tk.X, pady=5)
        else:
            self.custom_frame.pack_forget()

        today = datetime.now().date()
        if self.period_var.get() == "7":
            start_date = today - timedelta(days=7)
        elif self.period_var.get() == "30":
            start_date = today - timedelta(days=30)
        elif self.period_var.get() == "90":
            start_date = today - timedelta(days=90)
        elif self.period_var.get() == "month":
            start_date = today.replace(day=1)
        elif self.period_var.get() == "year":
            start_date = today.replace(month=1, day=1)
        elif self.period_var.get() == "custom":
            try:
                start_date = datetime.strptime(self.from_date.get(), "%Y-%m-%d").date()
                end_date = datetime.strptime(self.to_date.get(), "%Y-%m-%d").date()
            except:
                messagebox.showerror("Error", "Please enter dates in YYYY-MM-DD format")
                return
        else:
            start_date = today - timedelta(days=7)

        if self.period_var.get() != "custom":
            end_date = today

        for widget in self.charts_frame.winfo_children():
            widget.destroy()

        self.create_sales_trend_chart(start_date, end_date)
        self.create_top_items_chart(start_date, end_date)
        self.create_hourly_sales_chart(start_date, end_date)
        self.create_sales_per_staff_chart(start_date, end_date)

    def get_chart_size(self):
        self.charts_frame.update_idletasks()
        width = self.charts_frame.winfo_width()
        height = self.charts_frame.winfo_height()
        if width < 200 or height < 200:
            return (8, 4)
        return (width / 100, height / 100)

    def create_sales_trend_chart(self, start_date, end_date):
        query = """
        SELECT DATE(order_date) as date, SUM(total_amount) as daily_sales
        FROM orders
        WHERE DATE(order_date) BETWEEN %s AND %s
        GROUP BY DATE(order_date)
        ORDER BY DATE(order_date)
        """
        data = self.db.execute_query(query, (start_date, end_date), fetch=True)
        if not data:
            return

        dates = [row['date'].strftime('%Y-%m-%d') for row in data]
        amounts = [float(row['daily_sales']) for row in data]

        fig, ax = plt.subplots(figsize=self.get_chart_size(), constrained_layout=True)
        ax.plot(dates, amounts, marker='o')
        ax.set_title('Daily Sales Trend')
        ax.set_xlabel('Date')
        ax.set_ylabel('Sales Amount ($)')
        ax.grid(True)
        ax.tick_params(axis='x', rotation=45)

        canvas = FigureCanvasTkAgg(fig, master=self.charts_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)

    def create_top_items_chart(self, start_date, end_date):
        query = """
        SELECT m.name, SUM(oi.quantity) as total_quantity
        FROM order_items oi
        JOIN menu_items m ON oi.menu_item_id = m.id
        JOIN orders o ON oi.order_id = o.id
        WHERE DATE(o.order_date) BETWEEN %s AND %s
        GROUP BY m.name
        ORDER BY total_quantity DESC
        LIMIT 10
        """
        data = self.db.execute_query(query, (start_date, end_date), fetch=True)
        if not data:
            return

        items = [row['name'] for row in data]
        quantities = [row['total_quantity'] for row in data]

        fig, ax = plt.subplots(figsize=self.get_chart_size(), constrained_layout=True)
        ax.barh(items, quantities)
        ax.set_title('Top Selling Menu Items')
        ax.set_xlabel('Quantity Sold')
        ax.grid(True)

        canvas = FigureCanvasTkAgg(fig, master=self.charts_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)

    def create_hourly_sales_chart(self, start_date, end_date):
        query = """
        SELECT HOUR(order_date) as hour, SUM(total_amount) as hourly_sales
        FROM orders
        WHERE DATE(order_date) BETWEEN %s AND %s
        GROUP BY HOUR(order_date)
        ORDER BY HOUR(order_date)
        """
        data = self.db.execute_query(query, (start_date, end_date), fetch=True)
        if not data:
            return

        hours = [f"{row['hour']}:00" for row in data]
        amounts = [float(row['hourly_sales']) for row in data]

        fig, ax = plt.subplots(figsize=self.get_chart_size(), constrained_layout=True)
        ax.bar(hours, amounts)
        ax.set_title('Hourly Sales Distribution')
        ax.set_xlabel('Hour of Day')
        ax.set_ylabel('Sales Amount ($)')
        ax.grid(True)
        ax.tick_params(axis='x', rotation=45)

        canvas = FigureCanvasTkAgg(fig, master=self.charts_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)

    def create_sales_per_staff_chart(self, start_date, end_date):
        frame = ttk.Frame(self.charts_frame)
        frame.pack(expand=True, fill=tk.BOTH, pady=10)

        query = """
        SELECT s.name, COALESCE(SUM(ss.sale_amount), 0) AS total_sales
        FROM staff s
        LEFT JOIN staff_sales ss ON s.id = ss.staff_id AND ss.sale_date BETWEEN %s AND %s
        WHERE s.is_active = 1
        GROUP BY s.id, s.name
        ORDER BY total_sales DESC
        """
        data = self.db.execute_query(query, (start_date, end_date), fetch=True)
        if not data:
            ttk.Label(frame, text="No sales data available for selected period.").pack()
            return

        names = [row['name'] for row in data]
        totals = [float(row['total_sales']) for row in data]

        fig, ax = plt.subplots(figsize=self.get_chart_size(), constrained_layout=True)
        ax.barh(names, totals, color='teal')
        ax.set_title(f"Total Sales per Staff ({start_date} to {end_date})")
        ax.set_xlabel("Sales Amount ($)")
        ax.invert_yaxis()
        ax.grid(axis='x')

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)