
import logging
import time
from pathlib import Path

from pipeline.extract import extract_data
from pipeline.transform import transform_data
from pipeline.validate import validate_data
from pipeline.load import load_data
from database.load_to_db import load_sales_to_database


# Create a folder for saving pipeline logs
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Save logs to both the terminal and a log file
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "pipeline.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)

logger = logging.getLogger(__name__)


def run_pipeline():
    start_time = time.time()

    logger.info("Starting the sales data pipeline")

    try:
        # Read the sales CSV file
        logger.info("Reading sales data...")
        raw_data = extract_data("sales.csv")
        logger.info("Successfully read %s records", len(raw_data))

        # Clean and prepare the data
        logger.info("Cleaning sales data...")
        transformed_data = transform_data(raw_data)
        logger.info("Prepared %s records", len(transformed_data))

        # Check data quality
        logger.info("Checking data quality...")
        valid_data, invalid_data = validate_data(transformed_data)

        logger.info("Valid records: %s", len(valid_data))
        logger.info("Invalid records: %s", len(invalid_data))

        if valid_data.empty:
            logger.warning("No valid records found. Stopping the pipeline.")
            return

        # Save the cleaned data
        logger.info("Saving processed sales data...")
        load_data(valid_data)

        # Store the data in PostgreSQL
        logger.info("Saving sales data to PostgreSQL...")
        load_sales_to_database()

        elapsed_time = round(time.time() - start_time, 2)

        logger.info("Sales data pipeline completed successfully!")
        logger.info("Total execution time: %s seconds", elapsed_time)

    except Exception:
        logger.exception("Something went wrong while running the pipeline.")
        raise


if __name__ == "__main__":
    run_pipeline()
