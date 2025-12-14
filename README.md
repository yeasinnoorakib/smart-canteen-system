# Smart Canteen System

## Author
**Mohammad Yasin Nur Akib**  
Computer Science & Technology  
Nanjing University of Information Science & Technology  

---

## 📌 Project Overview
The **Smart Canteen System** is designed to simplify and automate the management of canteen operations. It covers a range of functionalities including **menu management**, **inventory tracking**, **staff management**, **order management**, and **sales analytics**. The system is developed using **Python** with **Tkinter** for the user interface and **MySQL** for the database.

The primary goal is to provide a user-friendly platform for **canteen administrators** and **staff** to manage daily operations efficiently.

---

## 🎯 Key Features
- **Admin Dashboard**: A comprehensive overview for the admin to manage canteen operations, including inventory, menu items, and staff.
- **Menu Management**: Allows the admin to add, edit, delete, and view menu items.
- **Inventory Management**: Track stock levels, add new items, and manage suppliers.
- **Sales Analytics**: Real-time data analysis on sales, top-selling items, and staff performance.
- **QR Code Ordering**: Generate and manage QR codes for easy customer ordering.
- **Staff Management**: Administer staff details, manage roles, and view sales performance.
- **Notifications**: Get alerts for low stock items, pending orders, and other critical updates.

---

## 🛠 Technologies Used
- **Python** (Tkinter for GUI)
- **MySQL** (Database for storing data)
- **Matplotlib** (For generating charts and graphs)
- **qrcode** (For generating QR codes)
- **Flask** (API for mobile integration)
- **JWT** (For secure user authentication)

---

## 🗄 Database Design
The system uses a **MySQL database** with tables for:
- **Users**: Stores information about admins, staff, and customers.
- **Menu Items**: Information about the menu, including prices and descriptions.
- **Inventory**: Tracks stock levels, suppliers, and product details.
- **Orders**: Keeps records of customer orders, status, and total amounts.
- **Notifications**: Notifies admins and staff of important events (e.g., low stock).

---

## ⚙️ Installation & Setup

### Prerequisites:
1. Install **XAMPP** or **WAMP** (or any LAMP stack).
2. Install **Python** (make sure it's in your system's PATH).
3. Install **MySQL** or use **phpMyAdmin** for managing the database.

### Steps:
1. Clone the repository to your local machine.
2. Import the `db.sql` file into **phpMyAdmin** or your MySQL client to create the required tables.
3. Update the **config.py** file with your database connection details.
4. Run the **main.py** file to start the application.

---

## 📊 Analytics
The system includes the **Analytics Module** for admins to:
- View **sales trends** over selected time periods.
- Analyze **top-selling menu items**.
- View **staff performance** through sales data.

---

## 🔒 Security and Authentication
- **User Roles**: Admin, Staff, and Customer
- Admins have full control over the system, while staff can manage orders.
- **JWT-based Authentication** for secure login and API access.

---

## 📄 Project Report
A detailed report is available in the repository, explaining the **system architecture**, **feature implementation**, and **future directions** for the project.

---

## 📜 License
This project is developed for **academic and educational purposes** only.

---

© 2025 **Mohammad Yasin Nur Akib**
