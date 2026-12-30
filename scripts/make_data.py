import pandas as pd
import numpy as np

rng = np.random.default_rng(42)
dates = pd.date_range("2026-01-01", periods=90)
drivers = ["Amina", "Brian", "Cynthia", "David", "Esther",
           "Felix", "Grace", "Hassan", "Irene", "James"]

rows = []
for number, driver in enumerate(drivers, start=1):
    vehicle = f"V{number:02d}"
    for date in dates:
        km = rng.uniform(50, 250)
        # 3 hidden problem cars
        km_per_litre = 7 if vehicle == "V07" else 10
        idle = rng.integers(90, 180) if vehicle == "V03" else rng.integers(10, 60)
        speed = rng.integers(100, 130) if vehicle == "V05" else rng.integers(60, 90)

        rows.append({"date": date, "vehicle_id": vehicle, "driver": driver,
                     "distance_km": round(km, 1),
                     "fuel_litres": round(km / km_per_litre, 1),
                     "idle_minutes": idle, "max_speed_kmh": speed})

df = pd.DataFrame(rows)

# 20 missing fuel readings, like a broken sensor
broken = rng.choice(df.index, 20, replace=False)
df.loc[broken, "fuel_litres"] = np.nan

df.to_csv("data/fleet_data.csv", index=False)
print(df.shape)
print(df.head())