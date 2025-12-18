from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys

sys.path.append('/opt/airflow')
from src.job3_analytics import run_analytics

default_args = {
    'owner': 'student_team',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
    'start_date': datetime(2023, 1, 1),
}

with DAG(
    'dag3_daily_analytics',
    default_args=default_args,
    description='Aggregates events data daily',
    schedule_interval='@daily',
    catchup=False
) as dag:

    task_analyze = PythonOperator(
        task_id='calculate_daily_metrics',
        python_callable=run_analytics
    )