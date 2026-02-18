from fastapi import FastAPI
from pydantic import BaseModel
import time
import uuid
import random
import pickle
import os
import sqlite3

app = FastAPI()

# Load models
models = {}
with open("api/models/model_A.pkl", "rb") as f:
    models["A"] = pickle.load(f)

with open("api/models/model_B.pkl", "rb") as f:
    models["B"] = pickle.load(f)

# Database setup
DB_NAME = "ab_test_logs.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            request_id TEXT PRIMARY KEY,
            timestamp TEXT,
            model_variant TEXT,
            input_features TEXT,
            prediction REAL,
            latency_ms REAL
        )
    """)
    conn.commit()
    conn.close()

init_db()

class PredictionRequest(BaseModel):
    features: list[float]

@app.post("/predict")
async def predict(request: PredictionRequest):
    start_time = time.time()
    request_id = str(uuid.uuid4())

    # 50/50 traffic split
    model_variant = "A" if random.random() < 0.5 else "B"
    model = models[model_variant]

    # Make prediction
    prediction_result = model.predict([request.features])[0]

    latency_ms = (time.time() - start_time) * 1000

    # Log to database
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO predictions VALUES (?, ?, ?, ?, ?, ?)",
        (
            request_id,
            time.strftime("%Y-%m-%d %H:%M:%S"),
            model_variant,
            str(request.features),
            float(prediction_result),
            latency_ms,
        ),
    )
    conn.commit()
    conn.close()

    return {
        "request_id": request_id,
        "model_variant": model_variant,
        "prediction": float(prediction_result),
        "latency_ms": latency_ms,
    }
