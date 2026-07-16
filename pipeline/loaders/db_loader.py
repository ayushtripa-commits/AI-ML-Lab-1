import pandas as pd
from pipeline.loaders.db_connection import engine

# Read the data
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_json("data/raw/products.json")
orders = pd.read_csv("data/raw/orders.csv")

# Load into PostgreSQL
customers.to_sql(
    "customers",
    con=engine,
    if_exists="append",
    index=False
)

products.to_sql(
    "products",
    con=engine,
    if_exists="append",
    index=False
)

orders.to_sql(
    "orders",
    con=engine,
    if_exists="append",
    index=False
)

print("✅ All Data Loaded Successfully!")