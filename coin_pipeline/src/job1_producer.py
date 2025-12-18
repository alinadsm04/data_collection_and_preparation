import time
import json
import requests
from kafka import KafkaProducer 
from datetime import datetime

KAFKA_TOPIC = 'raw_events'
KAFKA_SERVER = 'kafka:9092'
API_URL = 'https://api.coinpaprika.com/v1/tickers'

def fetch_and_produce():
    producer = KafkaProducer(
        bootstrap_servers=[KAFKA_SERVER],
        value_serializer=lambda x: json.dumps(x).encode('utf-8')
    )

    end_time = time.time() + 540 
    
    print("Starting ingestion loop:")
    
    while time.time() < end_time:
        try:
            response = requests.get(API_URL)
            if response.status_code == 200:
                data = response.json()
                for coin in data[:20]: 
                    message = {
                        'ingest_timestamp': datetime.now().isoformat(),
                        'data': coin
                    }
                    producer.send(KAFKA_TOPIC, value=message)
                
                print(f"Sent {len(data[:20])} records to Kafka at {datetime.now()}")
            else:
                print(f"API Error: {response.status_code}")
                
        except Exception as e:
            print(f"Error: {e}")

        time.sleep(30)

    producer.close()
    print("Job finished.")

if __name__ == "__main__":
    fetch_and_produce()