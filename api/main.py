
from fastapi import FastAPI
from sqlalchemy import text
from database.connection import engine

app = FastAPI(
    title="Sales Analytics API",
    description="API for the Automated Data Pipeline & Analytics System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Sales Analytics API is running!"}


@app.get("/sales")
def get_sales():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM sales"))
        return [dict(row._mapping) for row in result]


@app.get("/analytics/revenue")
def get_total_revenue():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT SUM(total_amount) FROM sales")
        )
        return {"total_revenue": result.scalar()}


@app.get("/analytics/regions")
def get_revenue_by_region():
    query = """
        SELECT region, SUM(total_amount) AS revenue
        FROM sales
        GROUP BY region
        ORDER BY revenue DESC
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        return [dict(row._mapping) for row in result]


@app.get("/analytics/products")
def get_product_revenue():
    query = """
        SELECT product, SUM(total_amount) AS revenue
        FROM sales
        GROUP BY product
        ORDER BY revenue DESC
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        return [dict(row._mapping) for row in result]
