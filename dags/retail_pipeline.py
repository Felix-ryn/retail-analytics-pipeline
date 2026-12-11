from datetime import datetime, timedelta
from pathlib import Path
import sys

from airflow import DAG

from airflow.operators.python import PythonOperator

PROJECT = Path("/opt/airflow/project")

sys.path.insert(0, str(PROJECT))

from src.ingestion.ingest import ingest

from src.validation.validate import validate_and_clean

from src.transformation.build_warehouse import build_warehouse

from src.modeling.segment_customers import create_segments

from src.analytics.create_reports import create_reports


default_args = {

    "owner": "data-engineering-team",

    "depends_on_past": False,

    "retries": 2,

    "retry_delay": timedelta(minutes=2)

}


with DAG(

    dag_id="retail_analytics_pipeline",

    description="End-to-end Retail Analytics Pipeline",

    start_date=datetime(2026, 1, 1),

    schedule=None,

    catchup=False,

    default_args=default_args,

    tags=["retail", "data-engineering"]

) as dag:

    task_ingestion = PythonOperator(

        task_id="ingest_data",

        python_callable=ingest

    )

    task_validation = PythonOperator(

        task_id="validate_and_clean",

        python_callable=validate_and_clean

    )

    task_warehouse = PythonOperator(

        task_id="build_star_schema",

        python_callable=build_warehouse

    )

    task_modeling = PythonOperator(

        task_id="customer_segmentation",

        python_callable=create_segments

    )

    task_analytics = PythonOperator(

        task_id="generate_analytics",

        python_callable=create_reports

    )

    (
        task_ingestion
        >> task_validation
        >> task_warehouse
        >> task_modeling
        >> task_analytics
    )