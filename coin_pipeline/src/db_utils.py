import sqlalchemy
from sqlalchemy import create_engine
import os

DB_PATH = '/opt/airflow/data/app.db'

def get_engine():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    engine = create_engine(f'sqlite:///{DB_PATH}', echo=False)
    return engine