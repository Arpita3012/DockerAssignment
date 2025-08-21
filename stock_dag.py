from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys

sys.path.append("/opt/airflow/scripts")
from fetch_and_load import run

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email_on_failure": True,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="stock_market_pipeline",
    default_args=default_args,
    description="Fetch and store stock market data daily",
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["stocks"],
) as dag:

    fetch_and_store_task = PythonOperator(
        task_id="fetch_and_store_stock_data",
        python_callable=run,
        op_args=["AAPL"],
    )

    fetch_and_store_task
