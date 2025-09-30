from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Fraud Scoring API", version="1.0")

# charge le modèle local (posé par le notebook)
MODEL = joblib.load("models/fraud_model.joblib")

class Tx(BaseModel):
    amount: float
    device_mobile: int
    ip_risk: float

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/score")
def score(tx: Tx):
    x = np.array([[tx.amount, tx.device_mobile, tx.ip_risk]])
    proba = float(MODEL.predict_proba(x)[0,1])
    decision = "ALLOW" if proba < 0.60 else ("2FA" if proba < 0.90 else "BLOCK")
    return {"fraud_score": round(proba, 4), "decision": decision}
