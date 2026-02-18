import sqlite3
import os

# Create db folder if it doesn't exist
if not os.path.exists("db"):
    os.makedirs("db")

# Connect to database
conn = sqlite3.connect("db/lesson.db")
cursor = conn.cursor()

# Drop tables if they already exist
cursor.executescript("""
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS line_items;
DROP TABLE IF EXISTS products;
""")

# Create tables
cursor.executescript("""
CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    employee_id INTEGER,
    order_date TEXT,
    FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price REAL
);

CREATE TABLE line_items (
    line_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
);
""")

# Insert employees
employees = [
    (1, "John", "Smith"),
    (2, "Jane", "Doe"),
    (3, "Emily", "Johnson"),
    (4, "Michael", "Brown")
]

cursor.executemany("INSERT INTO employees VALUES (?, ?, ?);", employees)

# Insert products
products = [
    (1, "Laptop", 1000.00),
    (2, "Phone", 600.00),
    (3, "Tablet", 400.00),
    (4, "Monitor", 300.00)
]

cursor.executemany("INSERT INTO products VALUES (?, ?, ?);", products)

# Insert orders
orders = [
    (1, 1, "2024-01-01"),
    (2, 2, "2024-01-02"),
    (3, 1, "2024-01-03"),
    (4, 3, "2024-01-04"),
    (5, 4, "2024-01-05")
]

cursor.executemany("INSERT INTO orders VALUES (?, ?, ?);", orders)

# Insert line items
line_items = [
    (1, 1, 1, 1),
    (2, 1, 2, 2),
    (3, 2, 3, 3),
    (4, 3, 4, 4),
    (5, 4, 1, 1),
    (6, 5, 2, 1),
    (7, 5, 3, 2)
]

cursor.executemany("INSERT INTO line_items VALUES (?, ?, ?, ?);", line_items)

conn.commit()
conn.close()

print("lesson.db created successfully inside db folder.")
