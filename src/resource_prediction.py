def forecast_resources(df):
    df["Predicted_Oxygen"] = (df["Emergency_Cases"] * 1.3).astype(int)
    df["Predicted_Ventilators"] = (df["Emergency_Cases"] * 0.35).astype(int)
    return df