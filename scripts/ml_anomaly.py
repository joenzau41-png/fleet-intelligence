import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/fleet_clean.csv")

# the clues the model looks at
features = ["idle_minutes", "max_speed_kmh", "km_per_litre"]

model = IsolationForest(n_estimators=200, contamination=0.1, random_state=42)

# -1 means unusual, 1 means normal
df["unusual"] = model.fit_predict(df[features]) == -1

print(df.groupby("vehicle_id")["unusual"].sum())
df.to_csv("data/fleet_anomalies.csv", index=False)