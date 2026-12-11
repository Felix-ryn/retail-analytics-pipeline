from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

RAW = ROOT / "data/raw/online_retail.parquet"

PROCESSED = ROOT / "data/processed"

QUARANTINE = ROOT / "data/quarantine"

REQUIRED = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]


def validate_and_clean():

    PROCESSED.mkdir(parents=True, exist_ok=True)
    QUARANTINE.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(RAW)

    missing_columns = set(REQUIRED) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    df["InvoiceNo"] = df["InvoiceNo"].astype(str).str.strip()
    df["StockCode"] = df["StockCode"].astype(str).str.strip()

    df["Description"] = df["Description"].astype("string").str.strip()

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df["CustomerID"] = pd.to_numeric(
        df["CustomerID"], errors="coerce"
    )

    df["CustomerID"] = df["CustomerID"].astype("Int64")

    # Data quality rules

    reasons = pd.Series(
        "",
        index=df.index,
        dtype="string"
    )

    checks = [
        (
            df["InvoiceNo"].str.upper().str.startswith("C"),
            "cancellation"
        ),
        (
            df["CustomerID"].isna(),
            "missing_customer_id"
        ),
        (
            df["Quantity"].isna() | (df["Quantity"] <= 0),
            "invalid_quantity"
        ),
        (
            df["UnitPrice"].isna() | (df["UnitPrice"] <= 0),
            "invalid_unit_price"
        ),
        (
            df["InvoiceDate"].isna(),
            "invalid_invoice_date"
        ),
        (
            df["StockCode"].isna() | (df["StockCode"] == ""),
            "missing_stock_code"
        ),
        (
            df["Description"].isna() | (df["Description"] == ""),
            "missing_description"
        )
    ]

    for mask, reason in checks:

        reasons = reasons.mask(
            mask & (reasons == ""),
            reason
        )

    df["rejection_reason"] = reasons

    rejected = df[
        df["rejection_reason"] != ""
    ].copy()

    clean = df[
        df["rejection_reason"] == ""
    ].drop(columns=["rejection_reason"]).copy()

    # Remove exact duplicate rows

    clean = clean.drop_duplicates()

    clean["CustomerID"] = clean["CustomerID"].astype("int64")

    clean["Quantity"] = clean["Quantity"].astype("int64")

    # Revenue calculation

    clean["Revenue"] = (
        clean["Quantity"] * clean["UnitPrice"]
    )

    clean.to_parquet(
        PROCESSED / "sales_clean.parquet",
        index=False
    )

    rejected.to_parquet(
        QUARANTINE / "rejected_rows.parquet",
        index=False
    )

    print("Validation completed!")

    print(f"Raw rows: {len(df)}")

    print(f"Clean rows: {len(clean)}")

    print(f"Rejected rows: {len(rejected)}")

    if clean.empty:
        raise ValueError("No valid data remains")

    return len(clean)


if __name__ == "__main__":
    validate_and_clean()