import pandas as pd
import json
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DATA_PATH = os.path.join(BASE_DIR, '../data/raw_data.json')
CLEAN_DATA_PATH = os.path.join(BASE_DIR, '../data/clean_data.csv')


def run_cleaning():
    if not os.path.exists(RAW_DATA_PATH):
        logger.error(f"File not found: {RAW_DATA_PATH}")
        return

    logger.info("Loading raw data...")
    with open(RAW_DATA_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    initial_rows = len(df)


    df.drop_duplicates(subset=['link'], keep='first', inplace=True)

    df.dropna(subset=['name'], inplace=True)

    df['price_cleaned'] = df['price_raw'].astype(str).str.replace(r'\D+', '', regex=True)
    df['price'] = pd.to_numeric(df['price_cleaned'], errors='coerce')
    df['price'] = df['price'].fillna(0).astype(int)

    text_cols = ['name', 'address', 'developer', 'district']
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna("").astype(str).str.strip()

    target_columns = ['name', 'address', 'district', 'developer', 'price', 'link']
    existing_cols = [c for c in target_columns if c in df.columns]
    final_df = df[existing_cols]

    final_rows = len(final_df)
    logger.info(f"Cleaning finished. Rows: {initial_rows} -> {final_rows}")

    final_df.to_csv(CLEAN_DATA_PATH, index=False)
    logger.info(f"Saved to {CLEAN_DATA_PATH}")


if __name__ == "__main__":
    run_cleaning()