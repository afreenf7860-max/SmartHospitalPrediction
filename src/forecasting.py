import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

class BedForecasting:

    def __init__(self, model):
        self.model = model

    def predict_next_days(self, df, days=7):

        last = df["Emergency_Cases"].iloc[-1]

        future_emergency = [
            last + np.random.randint(-5, 6) for _ in range(days)
        ]

        future_emergency = [max(1, x) for x in future_emergency]

        predictions = self.model.predict(
            pd.DataFrame({"Emergency_Cases": future_emergency})
        )

        return pd.DataFrame({
            "Day": list(range(1, days+1)),
            "Predicted_Occupied_Beds": predictions.astype(int)
        })
st.subheader("🚨 Emergency AI Predictions")

# Simulated intelligent outputs (can later be ML-based)
predicted_critical = int(filtered_df["Emergency_Cases"].iloc[-1] * 0.35)
expected_icu = int(filtered_df["Emergency_Cases"].iloc[-1] * 0.25)

c1, c2 = st.columns(2)

c1.metric("Predicted Critical Cases", predicted_critical)
c2.metric("Expected ICU Demand", expected_icu)