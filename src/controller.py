import os

import joblib
import pandas as pd
import numpy as np
from fastapi import FastAPI
from src.entity import HouseRequest
from src.utils import create_features


# uvicorn src.controller:app --host 0.0.0.0 --port 8001    backend run command
app = FastAPI(title="Flat Price Prediction Backend API")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model = joblib.load(os.path.join(BASE_DIR, "src", "models", "catboost_pipeline.pkl"))
final_features = joblib.load(os.path.join(BASE_DIR, "src", "models", "final_features.pkl"))

@app.get("/")
def read_root():
    return {"message": "Welcome to the Flat Price Prediction Backend API"}

@app.post("/predict")
def predict_flat_price(house: HouseRequest):
    df = pd.DataFrame([create_features(house).model_dump()])

    df_final = df[final_features]
    price_log = model.predict(df_final)
    price = np.expm1(price_log)

    return {"predicted_price": float(price[0])}

