
import pandas as pd
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

PROCESSED_DATA_DIR = Path("data/processed")


def load_data(df: pd.DataFrame, file_name: str = "processed_sales.csv") -> Path:
    """
    Save validated transaction data into a processed CSV file.
    """

    logging.info("Starting data loading")

    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    output_path = PROCESSED_DATA_DIR / file_name

    df.to_csv(output_path, index=False)

    logging.info(f"Successfully saved {len(df)} records to {output_path}")

    return output_path


if __name__ == "__main__":
    from pipeline.extract import extract_data
    from pipeline.transform import transform_data
    from pipeline.validate import validate_data

    raw_data = extract_data("sales.csv")
    transformed_data = transform_data(raw_data)

    valid_data, invalid_data = validate_data(transformed_data)

    load_data(valid_data)

    print("\nProcessed data saved successfully!")
