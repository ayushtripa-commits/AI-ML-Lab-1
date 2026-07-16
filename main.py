from pipeline.extractors.csv_extractor import extract_csv
from pipeline.extractors.json_extractor import extract_json
from pipeline.transformers.customer_transformer import transform_customer
from pipeline.transformers.product_transformer import transform_product
from pipeline.transformers.order_transformer import transform_order
from pipeline.loaders.db_connection import engine
from pipeline.utils.logger import get_logger

logger = get_logger()

logger.info("ETL Pipeline Started")

# Extract
customers = extract_csv("data/raw/customers.csv")
products = extract_json("data/raw/products.json")
orders = extract_csv("data/raw/orders.csv")

# Transform
customers = transform_customer(customers)
products = transform_product(products)
orders = transform_order(orders)

# Load
customers.to_sql("customers", engine, if_exists="append", index=False)
products.to_sql("products", engine, if_exists="append", index=False)
orders.to_sql("orders", engine, if_exists="append", index=False)

logger.info("ETL Pipeline Completed Successfully")

print("✅ ETL Pipeline Executed Successfully!")