from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
import pandas as pd
from pathlib import Path
import joblib
import json

DATA_DIR = Path("/opt/airflow/data")
MODEL_PATH = Path("/opt/airflow/ml/models/fraud_model.joblib")

def fetch_features_from_mongo(**_):
    # 👉 Simulation : features minimalistes
    feats = pd.DataFrame([
        {"transaction_id":"txn_1","amount":120.5,"device_mobile":1,"ip_risk":0.2},
        {"transaction_id":"txn_2","amount":15.0,"device_mobile":0,"ip_risk":0.7},
        {"transaction_id":"txn_3","amount":85.9,"device_mobile":1,"ip_risk":0.1},
    ])
    feats.to_csv(DATA_DIR / "features.csv", index=False)

def batch_score(**_):
    model = joblib.load(MODEL_PATH)
    df = pd.read_csv(DATA_DIR / "features.csv")
    X = df[["amount","device_mobile","ip_risk"]]
    proba = model.predict_proba(X)[:,1]
    out = df.assign(fraud_score=proba)
    out.to_csv(DATA_DIR / "fraud_scores.csv", index=False)
    # 👉 simulation "write-back" : impression d’un JSON “Mongo-like”
    print(json.dumps(out.to_dict(orient="records"), indent=2))

with DAG(
    dag_id="ml_scoring_batch",
    start_date=datetime(2025,1,1),
    schedule="@daily",
    catchup=False,
    tags=["ml","demo"],
) as dag:

    fetch = PythonOperator(task_id="fetch_features_from_mongo", python_callable=fetch_features_from_mongo)
    score = PythonOperator(task_id="batch_score_and_write_back", python_callable=batch_score)

    fetch >> score
