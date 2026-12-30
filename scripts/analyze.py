import pandas as pd

df = pd.read_csv("data/fleet_clean.csv")

# mark the days a car went over our chosen limit
df["speeding"] = df["max_speed_kmh"] > 90

# one report card per car
report = df.groupby(["vehicle_id", "driver"]).agg(
    total_km=("distance_km", "sum"),
    total_fuel=("fuel_litres", "sum"),
    avg_idle=("idle_minutes", "mean"),
    speeding_days=("speeding", "sum"),
)

report["km_per_litre"] = report["total_km"] / report["total_fuel"]
report = report.round(1)

#print(report)
print(report.to_string())
report.to_csv("data/vehicle_report.csv")