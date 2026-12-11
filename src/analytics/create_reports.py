from pathlib import Path
import duckdb
import json

ROOT = Path(__file__).resolve().parents[2]

DB = ROOT / "data/warehouse/retail.duckdb"

OUT = ROOT / "reports/generated"


def create_reports():

    OUT.mkdir(
        parents=True,
        exist_ok=True
    )

    con = duckdb.connect(
        str(DB),
        read_only=True
    )

    try:

        # Daily Sales

        daily = con.execute("""
            SELECT
                CAST(invoice_date AS DATE) AS sales_date,
                ROUND(SUM(revenue), 2) AS revenue,
                SUM(quantity) AS items_sold,
                COUNT(DISTINCT invoice_no) AS orders

            FROM fact_sales

            GROUP BY 1

            ORDER BY 1
        """).df()

        # Top Products

        products = con.execute("""
            SELECT
                p.product_name,
                ROUND(SUM(f.revenue), 2) AS revenue

            FROM fact_sales f

            JOIN dim_product p
            USING(product_id)

            GROUP BY 1

            ORDER BY revenue DESC

            LIMIT 10
        """).df()

        # Top Countries

        countries = con.execute("""
            SELECT
                c.country,
                ROUND(SUM(f.revenue), 2) AS revenue

            FROM fact_sales f

            JOIN dim_customer c
            USING(customer_id)

            GROUP BY 1

            ORDER BY revenue DESC

            LIMIT 10
        """).df()

        # Summary

        summary = con.execute("""
            SELECT
                COUNT(DISTINCT invoice_no) AS orders,
                COUNT(DISTINCT customer_id) AS customers,
                ROUND(SUM(revenue), 2) AS total_revenue,
                SUM(quantity) AS items_sold

            FROM fact_sales
        """).fetchdf().iloc[0].to_dict()

    finally:

        con.close()

    daily.to_csv(
        OUT / "daily_sales.csv",
        index=False
    )

    products.to_csv(
        OUT / "top_products.csv",
        index=False
    )

    countries.to_csv(
        OUT / "top_countries.csv",
        index=False
    )

    with open(
        OUT / "summary.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            summary,
            file,
            indent=4,
            default=str
        )

    print("Analytics reports generated!")

    return summary


if __name__ == "__main__":
    create_reports()