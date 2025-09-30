from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
import pandas as pd
from pathlib import Path

DATA_DIR = Path("/opt/airflow/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

def extract_from_postgres(**_):
    # 👉 Simulation d’extraction OLTP : on génère un CSV de transactions
    df = pd.DataFrame([
        {"transaction_id":"txn_1","customer_id":"c_1","merchant_id":"m_1","amount":120.5,"currency":"EUR","status":"success","ts":"2025-09-29T10:00:00Z"},
        {"transaction_id":"txn_2","customer_id":"c_2","merchant_id":"m_1","amount":15.0,"currency":"EUR","status":"failed","ts":"2025-09-29T10:05:00Z"},
        {"transaction_id":"txn_3","customer_id":"c_1","merchant_id":"m_2","amount":85.9,"currency":"USD","status":"success","ts":"2025-09-29T10:10:00Z"},
    ])
    df.to_csv(DATA_DIR / "raw_transactions.csv", index=False)

with DAG(
    dag_id="elt_to_snowflake",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["elt","demo"],
) as dag:

    extract = PythonOperator(
        task_id="extract_from_postgres",
        python_callable=extract_from_postgres,
    )

    load_raw = BashOperator(
        task_id="load_to_snowflake_simulation",
        bash_command=(
            "echo '🔁 (demo) chargement raw -> Snowflake ... OK'; "
            "ls -l /opt/airflow/data/raw_transactions.csv"
        ),
    )

    run_dbt = BashOperator(
        task_id="run_dbt_models",
        bash_command="cd /opt/airflow/dbt_project && dbt run --no-write-json",
    )

    extract >> load_raw >> run_dbt
