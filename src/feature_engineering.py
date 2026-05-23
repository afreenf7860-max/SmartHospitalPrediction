import pandas as pd
import numpy as np
import os

def build_dataset():
    np.random.seed(42)

    # -------------------------
    # CREATE BASE DATASET
    # -------------------------
    n = 300

    df = pd.DataFrame({
        "Day": np.arange(n),
        "Total_Beds": np.random.randint(400, 600, n),
        "Emergency_Cases": np.random.randint(5, 80, n)
    })

    # -------------------------
    # CORE TARGET VARIABLE
    # -------------------------
    df["Occupied_Beds"] = (df["Total_Beds"] * np.random.uniform(0.65, 0.95, n)).astype(int)

    # -------------------------
    # RESOURCE FORECASTING
    # -------------------------
    df["Oxygen_Cylinders"] = (df["Emergency_Cases"] * 1.3).astype(int)
    df["Ventilators"] = (df["Emergency_Cases"] * 0.35).astype(int)

    # 🔥 IMPORTANT FIX (your missing column)
    df["ICU_Beds"] = (df["Emergency_Cases"] * 0.25).astype(int)

    # -------------------------
    # PRIORITY SYSTEM
    # -------------------------
    df["Priority"] = "Low"

    df.loc[df["Emergency_Cases"] >= 50, "Priority"] = "Critical"
    df.loc[(df["Emergency_Cases"] >= 30) & (df["Emergency_Cases"] < 50), "Priority"] = "High"
    df.loc[(df["Emergency_Cases"] >= 10) & (df["Emergency_Cases"] < 30), "Priority"] = "Medium"

    # -------------------------
    # SAVE DATASET
    # -------------------------
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/priority.csv", index=False)

    print("✅ Dataset created successfully with ICU_Beds included!")

if __name__ == "__main__":
    build_dataset()