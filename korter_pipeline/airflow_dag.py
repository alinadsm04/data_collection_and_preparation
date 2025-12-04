from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
import os

PROJECT_PATH = "/Users/damirmac/Desktop/Прилаги/Питончик/korter_pipeline"


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='korter_pipeline',
    default_args=default_args,
    description='Pipeline for scraping Korter.kz',
    schedule='@daily',
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['korter', 'scraping'],
) as dag:

    scrape_task = BashOperator(
        task_id='scrape_korter',
        bash_command=f'python3 {PROJECT_PATH}/src/scraper.py',
    )

    clean_task = BashOperator(
        task_id='clean_data',
        bash_command=f'python3 {PROJECT_PATH}/src/cleaner.py',
    )

    load_task = BashOperator(
        task_id='load_to_db',
        bash_command=f'python3 {PROJECT_PATH}/src/loader.py',
    )

    scrape_task >> clean_task >> load_task