from pipeline.loaders.db_connection import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("SELECT CURRENT_DATE"))
    print("Database Connected Successfully!")
    print(result.fetchone())