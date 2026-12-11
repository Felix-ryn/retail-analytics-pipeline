from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

CLEAN = ROOT / "data/processed/sales_clean.parquet"

DB = ROOT / "data/warehouse/retail.duckdb"


def build_warehouse():

    DB.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(CLEAN)

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"]
    )

    # Dimension Customer

    customers = (
        df[["CustomerID", "Country"]]
        .drop_duplicates("CustomerID")
        .rename(
            columns={
                "CustomerID": "customer_id",
                "Country": "country"
            }
        )
    )

    # Dimension Product

    products = (
        df[["StockCode", "Description"]]
        .drop_duplicates("StockCode")
        .rename(
            columns={
                "StockCode": "product_id",
                "Description": "product_name"
            }
        )
    )

    # Dimension Date

    dates = pd.DataFrame({
        "full_date": pd.to_datetime(
            df["InvoiceDate"].dt.date.unique()
        )
    })

    dates["date_key"] = (
        dates["full_date"]
        .dt.strftime("%Y%m%d")
        .astype("int64")
    )

    dates["year"] = dates["full_date"].dt.year

    dates["quarter"] = dates["full_date"].dt.quarter

    dates["month"] = dates["full_date"].dt.month

    dates["month_name"] = dates["full_date"].dt.month_name()

    dates["day"] = dates["full_date"].dt.day

    # Fact Sales

    fact = df.rename(
        columns={
            "InvoiceNo": "invoice_no",
            "StockCode": "product_id",
            "CustomerID": "customer_id",
            "Quantity": "quantity",
            "UnitPrice": "unit_price",
            "InvoiceDate": "invoice_date",
            "Revenue": "revenue"
        }
    )[
        [
            "invoice_no",
            "product_id",
            "customer_id",
            "invoice_date",
            "quantity",
            "unit_price",
            "revenue"
        ]
    ].copy()

    fact["date_key"] = (
        pd.to_datetime(fact["invoice_date"])
        .dt.strftime("%Y%m%d")
        .astype("int64")
    )

    # Save into DuckDB

    con = duckdb.connect(str(DB))

    try:

        con.register("customers_df", customers)
        con.register("products_df", products)
        con.register("dates_df", dates)
        con.register("fact_df", fact)

        con.execute("BEGIN TRANSACTION")

        con.execute("""
            CREATE OR REPLACE TABLE dim_customer
            AS SELECT * FROM customers_df
        """)

        con.execute("""
            CREATE OR REPLACE TABLE dim_product
            AS SELECT * FROM products_df
        """)

        con.execute("""
            CREATE OR REPLACE TABLE dim_date
            AS SELECT * FROM dates_df
        """)

        con.execute("""
            CREATE OR REPLACE TABLE fact_sales
            AS SELECT * FROM fact_df
        """)

        con.execute("COMMIT")

    except Exception:

        con.execute("ROLLBACK")
        raise

    finally:

        con.close()

    print("Data warehouse created successfully!")

    print(f"Fact rows: {len(fact)}")

    return len(fact)


if __name__ == "__main__":
    build_warehouse()