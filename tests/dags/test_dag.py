from pathlib import Path


def test_dag_file_exists():

    project = Path(__file__).resolve().parents[2]

    dag_file = project / "dags" / "retail_pipeline.py"

    assert dag_file.exists()