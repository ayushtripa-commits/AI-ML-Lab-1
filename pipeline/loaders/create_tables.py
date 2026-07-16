from sqlalchemy import text
from pipeline.loaders.db_connection import engine

queries = [

"""
CREATE TABLE IF NOT EXISTS customers(
customer_id INT PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
city VARCHAR(100)
);
""",

"""
CREATE TABLE IF NOT EXISTS products(
product_id INT PRIMARY KEY,
name VARCHAR(100),
price FLOAT
);
""",

"""
CREATE TABLE IF NOT EXISTS orders(
order_id INT PRIMARY KEY,
customer_id INT,
product_id INT,
quantity INT
);
"""

]

with engine.begin() as conn:
    for query in queries:
        conn.execute(text(query))

print("✅ Tables Created Successfully!")