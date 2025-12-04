import pandas as pd
import os
import logging
from sqlalchemy import create_engine

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLEAN_DATA_PATH = os.path.join(BASE_DIR, '../data/clean_data.csv')
DB_PATH = os.path.join(BASE_DIR, '../data/output.db')

DB_CONNECTION_STRING = f"sqlite:///{DB_PATH}"


def load_data():
    if not os.path.exists(CLEAN_DATA_PATH):
        logger.error(f"Clean data not found: {CLEAN_DATA_PATH}")
        return

    logger.info("Reading clean CSV...")
    df = pd.read_csv(CLEAN_DATA_PATH)

    logger.info("Connecting to Database...")
    engine = create_engine(DB_CONNECTION_STRING)


    df.to_sql('korter_flats', con=engine, if_exists='replace', index=False)

    logger.info(f"Successfully loaded {len(df)} rows into SQLite table 'korter_flats'.")

    verification_df = pd.read_sql("SELECT count(*) as count FROM korter_flats", engine)
    count = verification_df.iloc[0]['count']

    logger.info(f"Database verification success. Total rows in DB: {count}")

    sample = pd.read_sql("SELECT * FROM korter_flats LIMIT 1", engine)
    print("\nSAMPLE RECORD FROM DB:")
    print(sample.to_dict(orient='records')[0])



if __name__ == "__main__":
    load_data()