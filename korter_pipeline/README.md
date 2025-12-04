# Korter.kz Data Pipeline

**Course:** Data Collection & Preparation  
**Objective:** Build a complete ETL pipeline to scrape, clean and store real estate data from a dynamic website.

## 1. Website Description
**Target Website:** [Korter.kz (Astana New Buildings)](https://korter.kz/новостройки-астаны)

We chose **Korter.kz** because it is a dynamic, JavaScript-rendered Single Page Application.
*   **Dynamic Content:** The list of residential complexes is loaded dynamically.
*   **Pagination:** Requires interacting with "Next" buttons implemented as clickable `div` elements (not standard links).
*   **Data Points:** We extract name, address, district, developer, price and link.

## 2. Project Structure
```text
project/
│── airflow_dag.py
│── run_pipeline.py
│── requirements.txt 
│── README.md       
│── src/
│   ├── scraper.py   
│   ├── cleaner.py   
│   └── loader.py    
└── data/            
```

## 3. How to Run (Manual Execution)

First, install the required dependencies:

```text
pip install -r requirements.txt
```


You can run each step of the pipeline manually via terminal.

Step 1: Scraping
Opens a Chrome browser (Selenium), iterates through pages and saves raw data to JSON.

Step 2: Cleaning
Reads the JSON, removes duplicates, cleans price strings using Regex and fills missing values.

Step 3: Loading
Creates a SQLite database and loads the processed data using SQLAlchemy.

## 4. How to Run with Apache Airflow
To automate this pipeline to run once per day:

Ensure Apache Airflow is installed and initialized.
Copy the airflow_dag.py file to your Airflow DAGs folder (e.g., ~/airflow/dags/).
Important: Open airflow_dag.py and update the PROJECT_PATH variable to point to your project's root directory.
Start the Airflow:
```text
export AIRFLOW__CORE__DAGS_FOLDER=$(pwd)
airflow standalone
```
Go to http://localhost:8080 and authorize (there will be login and password for authorizing in the first lines of logs). Then find the korter_pipeline DAG and toggle it ON.
The pipeline is scheduled to run @daily. You can manually trigger it to test immediate execution.

## 5. Expected Output
After a successful run a SQLite database file is created at data/output.db.

Database Schema:

```text
Column	    Type	Description
name	    TEXT	Name of the residential complex
address	    TEXT	Physical address
district	TEXT	City district (e.g., Есильский)
developer	TEXT	Construction company name
price	    INTEGER	Price in KZT (0 if "Price on request")
link	    TEXT	Unique URL to the object

Sample Data:
+---------------------+-------------------+------------+-------------+----------+----------------------+
| name                | address           | district   | developer   | price    | link                 |
+---------------------+-------------------+------------+-------------+----------+----------------------+
| ЖК Imran            | ул. Жумекен Нажиме| Алматинский| Nomad Group | 0        |https://korter.kz/%D0%|
| ЖК Salman City      | ул. Казыбек би, 41| Нура       | Ulytau Group| 15925800 |https://korter.kz/s   |
| ЖК Altyn Säulet     | ул. Кайым Мухамедх| Нура       | Ulytau Group| 0        |https://korter.kz/%D0%|
+---------------------+-------------------+------------+-------------+----------+----------------------+
```

You can check the database with this command:
```text
sqlite3 data/output.db "SELECT * FROM korter_flats LIMIT 10;"
```

Team Members:

Alimzhan Damir 22B22B1501

Dusmukhambetova Alina 22B031172