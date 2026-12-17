
import pandas as pd
from sqlalchemy import text
from database.connection import engine

def load_sales_to_database():
    # Read processed sales CSV
    df = pd.read_csv("data/processed/processed_sales.csv")

    # Insert records into PostgreSQL
    df.to_sql(
        name="sales",
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"Successfully loaded {len(df)} records into PostgreSQL!")

if __name__ == "__main__":
    load_sales_to_database()
