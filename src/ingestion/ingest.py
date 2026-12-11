
from pathlib import Path
import json
import pandas as pd
from ucimlrepo import fetch_ucirepo

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"


def ingest():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print("Downloading UCI Online Retail dataset...")

    dataset = fetch_ucirepo(id=352)

    # Gabungkan ID dan fitur dataset
    df = pd.concat(
        [
            dataset.data.ids,
            dataset.data.features
        ],
        axis=1
    )

    output = RAW_DIR / "online_retail.parquet"
    df.to_parquet(output, index=False)

    metadata = {
        "dataset": "Online Retail",
        "publisher": "UCI Machine Learning Repository",
        "doi": "10.24432/C5BW33",
        "license": "CC BY 4.0",
        "access_date": "2026-12-11",
        "rows": len(df),
        "columns": df.columns.tolist()
    }

    with open(
        RAW_DIR / "metadata.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(metadata, file, indent=4)

    print("Ingestion completed!")
    print("Total rows:", len(df))
    print("Columns:", df.columns.tolist())


if __name__ == "__main__":
    ingest()
