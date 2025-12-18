import json
import pandas as pd
from kafka import KafkaConsumer
from src.db_utils import get_engine
from datetime import datetime

KAFKA_TOPIC = 'raw_events'
KAFKA_SERVER = 'kafka:9092'

def clean_and_store():
    consumer = KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=[KAFKA_SERVER],
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        group_id='cleaning_group_v1', 
        value_deserializer=lambda x: json.loads(x.decode('utf-8')),
        consumer_timeout_ms=5000 
    )

    raw_data = []
    print("Polling Kafka for new messages:")
    
    for message in consumer:
        raw_data.append(message.value)

    consumer.close()

    if not raw_data:
        print("No new messages found.")
        return

    print(f"Processing {len(raw_data)} records:")


    df_raw = pd.DataFrame(raw_data)
    
    df_json = pd.json_normalize(df_raw['data'])
    
    df_json['ingest_timestamp'] = df_raw['ingest_timestamp']

    cols = ['id', 'name', 'symbol', 'rank', 'quotes.USD.price', 'quotes.USD.volume_24h', 'last_updated', 'ingest_timestamp']
    df = df_json[cols].copy()

    df.rename(columns={
        'quotes.USD.price': 'price_usd',
        'quotes.USD.volume_24h': 'volume_24h',
    }, inplace=True)

    df['price_usd'] = pd.to_numeric(df['price_usd'], errors='coerce')
    df['volume_24h'] = pd.to_numeric(df['volume_24h'], errors='coerce')
    df['rank'] = pd.to_numeric(df['rank'], errors='coerce')
    
    df['last_updated'] = pd.to_datetime(df['last_updated'])
    df['ingest_timestamp'] = pd.to_datetime(df['ingest_timestamp'])

    df.dropna(subset=['symbol', 'price_usd'], inplace=True)

    df = df[df['price_usd'] > 0]


    engine = get_engine()
    df.to_sql('events', con=engine, if_exists='append', index=False)
    
    print("Data successfully written to SQLite 'events' table.")

if __name__ == "__main__":
    clean_and_store()