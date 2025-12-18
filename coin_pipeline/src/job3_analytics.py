import pandas as pd
from src.db_utils import get_engine
from datetime import datetime, timedelta

def run_analytics():
    engine = get_engine()
    
    query = "SELECT * FROM events"
    df = pd.read_sql(query, con=engine)
    
    if df.empty:
        print("No data in events table to analyze.")
        return

    df['ingest_timestamp'] = pd.to_datetime(df['ingest_timestamp'])
    
    df['date'] = df['ingest_timestamp'].dt.date
    
    summary = df.groupby(['date', 'symbol', 'name']).agg(
        min_price=('price_usd', 'min'),
        max_price=('price_usd', 'max'),
        avg_price=('price_usd', 'mean'),
        avg_volume=('volume_24h', 'mean'),
        record_count=('id', 'count')
    ).reset_index()

    summary['avg_price'] = summary['avg_price'].round(4)
    summary['avg_volume'] = summary['avg_volume'].round(2)

    summary.to_sql('daily_summary', con=engine, if_exists='append', index=False)
    
    print(f"Daily analytics computed. {len(summary)} rows written to 'daily_summary'.")

if __name__ == "__main__":
    run_analytics()