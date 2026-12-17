
import pandas as pd
import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

RAW_DATA_DIR = Path("data/raw")


def extract_data(file_name: str) -> pd.DataFrame:
    """
    Extract data from CSV or JSON files.
    """

    file_path = RAW_DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    logging.info(f"Extracting data from {file_name}")

    if file_path.suffix.lower() == ".csv":
        data = pd.read_csv(file_path)

    elif file_path.suffix.lower() == ".json":
        data = pd.read_json(file_path)

    else:
        raise ValueError("Only CSV and JSON files are supported.")

    logging.info(f"Successfully extracted {len(data)} records")

    return data


if __name__ == "__main__":
    df = extract_data("sales.csv")
    print(df.head())
