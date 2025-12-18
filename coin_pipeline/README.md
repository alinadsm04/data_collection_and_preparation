# CoinPaprika streaming & batch data pipeline

A complete end-to-end data pipeline demonstrating real-time ingestion, cleaning and analytical processing of cryptocurrency data. Built for the Final Project (Data Collection and Preparation discipline).

## Architecture overview

The system implements a multi-stage pipeline using Airflow for orchestration and Kafka for message buffering:

1.  **Ingestion (DAG 1)**: Fetches real-time tickers from Coinpaprika API every 30 seconds and produces messages to Kafka (`raw_events`).
2.  **Storage & Cleaning (DAG 2)**: An hourly batch job that consumes Kafka messages, cleans data using Pandas and stores it in SQLite (`events` table).
3.  **Analytics (DAG 3)**: A daily batch job that computes aggregated metrics (min/max/avg price) and stores results in a separate summary table (`daily_summary`).

## Tech stack

- **Orchestration**: Apache Airflow 2.7.1
- **Streaming**: Apache Kafka (Wurstmeister)
- **Processing**: Python 3.8, Pandas, SQLAlchemy
- **Storage**: SQLite 3
- **Containerization**: Docker & Docker Compose

## Quick start

### Prerequisites
- Docker and Docker Compose installed.

### Installation

1. Clone the repository and navigate to the project root:
   ```bash
   docker-compose up --build
   ```

2. Access the Airflow Web UI:
   - **URL**: `http://localhost:8080`
   - **Login**: `admin`
   - **Password**: `admin`

3. Unpause the DAGs in the following order:
   - `dag1_continuous_ingestion`
   - `dag2_hourly_cleaning`
   - `dag3_daily_analytics`

## Project structure

- `dags/`: Airflow DAG definitions
- `src/`: Core Python logic (Producers, Consumers, Analytics)
- `data/`: Persistent storage for SQLite databases
- `requirements.txt`: Python dependencies
