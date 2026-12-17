# automated-data-pipeline-analytics

Built a Python-based project to automate sales data extraction, cleaning, validation, and loading. Used Pandas to process sales data and PostgreSQL to store the records. Created FastAPI endpoints to access sales information and calculate revenue by region and product. Developed a Streamlit dashboard to display total revenue, transactions, units sold, and sales reports. Added logging, error handling, and Pytest to check that the pipeline works correctly.

## Technologies Used
- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- FastAPI
- Streamlit
- Pytest

## How to Run

1. Install the required packages:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the project folder and add your PostgreSQL connection:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@127.0.0.1:5432/sales_analytics
```

3. Run the pipeline:

```bash
python -m pipeline.run_pipeline
```

4. Start FastAPI:

```bash
python -m uvicorn api.main:app --reload
```

5. Start Streamlit in another terminal:

```bash
python -m streamlit run dashboard/app.py
```

6. Run tests:

```bash
python -m pytest tests/ -v
```

## Project Results
- Total records processed: 10
- Valid records: 10
- Invalid records: 0
- Total revenue: $6,200
- Units sold: 23

## GitHub

https://github.com/Chandanagoud30/automated-data-pipeline-analytics

## Project Screenshots

### Sales Analytics Dashboard

![Sales Analytics Dashboard](screenshots/dashboard.png)
