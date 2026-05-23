from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("models/occupancy_model.pkl")

@app.get("/predict")
def predict(emergency_cases: int):

    pred = model.predict([[emergency_cases]])

    return {
        "predicted_occupied_beds": int(pred[0])
    }