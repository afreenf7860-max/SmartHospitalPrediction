import pandas as pd
import joblib
import os
from sklearn.ensemble import RandomForestRegressor

df = pd.read_csv("data/processed/priority.csv")
df.columns = df.columns.str.strip()

X = df[["Emergency_Cases"]]
y = df["Occupied_Beds"]

model = RandomForestRegressor(n_estimators=150, random_state=42)
model.fit(X, y)

os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/occupancy_model.pkl")

print("✅ Model trained")