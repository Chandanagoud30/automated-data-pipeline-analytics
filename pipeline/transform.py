
import pandas as pd
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and transform sales transaction data.
    """

    logging.info("Starting data transformation")

    df = df.copy()

    # Remove duplicate transactions
    df = df.drop_duplicates(subset=["transaction_id"])

    # Remove rows with missing essential values
    df = df.dropna(
        subset=["transaction_id", "customer_id", "product", "quantity", "price"]
    )

    # Convert numeric columns
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Remove invalid numeric records
    df = df.dropna(subset=["quantity", "price"])

    # Remove invalid quantities and prices
    df = df[(df["quantity"] > 0) & (df["price"] >= 0)]

    # Calculate total transaction amount
    df["total_amount"] = df["quantity"] * df["price"]

    # Standardize region names
    df["region"] = df["region"].astype(str).str.strip().str.title()

    logging.info(f"Transformation completed: {len(df)} records")

    return df


if __name__ == "__main__":
    from pipeline.extract import extract_data

    raw_data = extract_data("sales.csv")
    transformed_data = transform_data(raw_data)

    print(transformed_data)
