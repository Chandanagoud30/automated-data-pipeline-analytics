
import pandas as pd
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


REQUIRED_COLUMNS = [
    "transaction_id",
    "customer_id",
    "product",
    "quantity",
    "price",
    "region",
    "total_amount"
]


def validate_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Validate transaction records and separate valid and invalid data.
    """

    logging.info("Starting data validation")

    df = df.copy()

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Check missing values
    missing_values = df[REQUIRED_COLUMNS].isnull().any(axis=1)

    # Check duplicate transaction IDs
    duplicate_ids = df["transaction_id"].duplicated(keep="first")

    # Check invalid quantities and prices
    invalid_quantity = df["quantity"] <= 0
    invalid_price = df["price"] < 0

    # Check incorrect transaction amounts
    incorrect_amount = (
        df["total_amount"] != df["quantity"] * df["price"]
    )

    invalid_records = (
        missing_values
        | duplicate_ids
        | invalid_quantity
        | invalid_price
        | incorrect_amount
    )

    valid_data = df[~invalid_records].copy()
    invalid_data = df[invalid_records].copy()

    logging.info(f"Valid records: {len(valid_data)}")
    logging.info(f"Invalid records: {len(invalid_data)}")

    return valid_data, invalid_data


if __name__ == "__main__":
    from pipeline.extract import extract_data
    from pipeline.transform import transform_data

    raw_data = extract_data("sales.csv")
    transformed_data = transform_data(raw_data)

    valid_data, invalid_data = validate_data(transformed_data)

    print("\nVALID TRANSACTIONS:")
    print(valid_data)

    print("\nINVALID TRANSACTIONS:")
    print(invalid_data)
