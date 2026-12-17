
import streamlit as st
import pandas as pd
from sqlalchemy import text
from database.connection import engine

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Analytics Dashboard")
st.caption("Automated Data Pipeline & Analytics System")

# Load sales data
@st.cache_data(ttl=60)
def load_sales():
    query = "SELECT * FROM sales"
    with engine.connect() as connection:
        return pd.read_sql(text(query), connection)

df = load_sales()

# KPI metrics
total_revenue = df["total_amount"].sum()
total_transactions = len(df)
total_units = df["quantity"].sum()
average_order_value = total_revenue / total_transactions if total_transactions else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Transactions", total_transactions)
col3.metric("Units Sold", int(total_units))
col4.metric("Average Order Value", f"${average_order_value:,.2f}")

st.divider()

# Revenue by region
st.subheader("Revenue by Region")
region_data = df.groupby("region")["total_amount"].sum().sort_values(ascending=False)
st.bar_chart(region_data)

# Revenue by product
st.subheader("Revenue by Product")
product_data = df.groupby("product")["total_amount"].sum().sort_values(ascending=False)
st.bar_chart(product_data)

# Sales records
st.subheader("Sales Transactions")
st.dataframe(df, use_container_width=True)
