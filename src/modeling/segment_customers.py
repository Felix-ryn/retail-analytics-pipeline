from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[2]

DB = ROOT / "data/warehouse/retail.duckdb"

OUT = ROOT / "data/processed/customer_segments.parquet"


def create_segments():

    con = duckdb.connect(str(DB))

    try:

        rfm = con.execute("""
            SELECT
                customer_id,

                DATE_DIFF(
                    'day',
                    MAX(CAST(invoice_date AS DATE)),
                    (
                        SELECT MAX(CAST(invoice_date AS DATE))
                        + INTERVAL 1 DAY
                        FROM fact_sales
                    )
                ) AS recency,

                COUNT(DISTINCT invoice_no) AS frequency,

                SUM(revenue) AS monetary

            FROM fact_sales

            GROUP BY customer_id
        """).df()

    finally:

        con.close()

    if len(rfm) < 4:
        raise ValueError(
            "Minimal empat pelanggan dibutuhkan"
        )

    # Log transformation

    features = rfm[
        ["recency", "frequency", "monetary"]
    ].clip(lower=0)

    transformed = np.log1p(features)

    # Standardization

    scaler = StandardScaler()

    scaled = scaler.fit_transform(transformed)

    # K-Means

    model = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=10
    )

    rfm["cluster"] = model.fit_predict(scaled)

    # Segment interpretation

    ranking = (
        rfm.groupby("cluster")["monetary"]
        .mean()
        .sort_values(ascending=False)
    )

    names = [
        "High Value",
        "Loyal",
        "Potential",
        "Low Value"
    ]

    mapping = {
        cluster: names[i]
        for i, cluster in enumerate(ranking.index)
    }

    rfm["segment"] = rfm["cluster"].map(mapping)

    OUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    rfm.to_parquet(
        OUT,
        index=False
    )

    con = duckdb.connect(str(DB))

    try:

        con.register("segments_df", rfm)

        con.execute("""
            CREATE OR REPLACE TABLE customer_segments
            AS SELECT * FROM segments_df
        """)

    finally:

        con.close()

    print("Customer segmentation completed!")

    print(
        rfm.groupby("segment").size()
    )

    return len(rfm)


if __name__ == "__main__":
    create_segments()