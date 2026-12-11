from pathlib import Path

import duckdb
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent

DB = ROOT / "data/warehouse/retail.duckdb"

st.set_page_config(
    page_title="Retail Analytics",
    layout="wide"
)

st.title("Retail Sales & Customer Analytics")

st.caption(
    "UCI Online Retail | Data Warehouse | RFM + K-Means"
)

if not DB.exists():

    st.warning(
        "Data warehouse belum tersedia. "
        "Jalankan pipeline terlebih dahulu."
    )

    st.stop()

con = duckdb.connect(
    str(DB),
    read_only=True
)

try:

    summary = con.execute("""
        SELECT
            COUNT(DISTINCT invoice_no) orders,
            COUNT(DISTINCT customer_id) customers,
            SUM(revenue) revenue,
            SUM(quantity) items

        FROM fact_sales
    """).fetchdf().iloc[0]

    daily = con.execute("""
        SELECT
            CAST(invoice_date AS DATE) date,
            SUM(revenue) revenue

        FROM fact_sales

        GROUP BY 1

        ORDER BY 1
    """).df()

    segments = con.execute("""
        SELECT
            segment,
            COUNT(*) customers,
            ROUND(AVG(monetary), 2) avg_spend

        FROM customer_segments

        GROUP BY 1

        ORDER BY avg_spend DESC
    """).df()

    products = con.execute("""
        SELECT
            p.product_name,
            SUM(f.revenue) revenue

        FROM fact_sales f

        JOIN dim_product p
        USING(product_id)

        GROUP BY 1

        ORDER BY 2 DESC

        LIMIT 10
    """).df()

    countries = con.execute("""
        SELECT
            c.country,
            SUM(f.revenue) revenue

        FROM fact_sales f

        JOIN dim_customer c
        USING(customer_id)

        GROUP BY 1

        ORDER BY 2 DESC

        LIMIT 10
    """).df()

finally:

    con.close()

# KPI

# KPI

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Revenue",
    f"£{summary['revenue']:,.2f}"
)

col2.metric(
    "Orders",
    f"{summary['orders']:,.0f}"
)

col3.metric(
    "Customers",
    f"{summary['customers']:,.0f}"
)

col4.metric(
    "Items Sold",
    f"{summary['items']:,.0f}"
)

# Daily Revenue

st.subheader("Daily Revenue")

fig = px.line(
    daily,
    x="date",
    y="revenue",
    title="Daily Sales Revenue"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Product and Country

left, right = st.columns(2)

with left:

    st.subheader("Top 10 Products")

    fig = px.bar(
        products,
        x="revenue",
        y="product_name",
        orientation="h"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Top 10 Countries")

    fig = px.bar(
        countries,
        x="revenue",
        y="country",
        orientation="h"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Customer Segmentation

st.subheader("Customer Segmentation")

st.dataframe(
    segments,
    use_container_width=True
)