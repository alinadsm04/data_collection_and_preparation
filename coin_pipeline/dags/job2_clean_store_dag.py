from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys

sys.path.append('/opt/airflow')
from src.job2_cleaner import clean_and_store

default_args = {
    'owner': 'student_team',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
    'start_date': datetime(2023, 1, 1),
}

with DAG(
    'dag2_hourly_cleaning',
    default_args=default_args,
    description='Reads Kafka, cleans data, writes to SQLite',
    schedule_interval='@hourly',
    catchup=False
) as dag:

    task_clean = PythonOperator(
        task_id='clean_kafka_to_sqlite',
        python_callable=clean_and_store
    )