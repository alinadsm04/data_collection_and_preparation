from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

sys.path.append('/opt/airflow')
from src.job1_producer import fetch_and_produce

default_args = {
    'owner': 'student_team',
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
    'start_date': datetime(2023, 1, 1),
}

with DAG(
    'dag1_continuous_ingestion',
    default_args=default_args,
    description='Fetches data every 30s for a duration, runs every 10 mins',
    schedule_interval='*/10 * * * *',
    catchup=False,
    max_active_runs=1
) as dag:

    task_ingest = PythonOperator(
        task_id='fetch_coinpaprika_to_kafka',
        python_callable=fetch_and_produce
    )