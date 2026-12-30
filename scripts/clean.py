import pandas as pd

# open the file, and read "date" as real dates
df = pd.read_csv("data/fleet_data.csv", parse_dates=["date"])

# how far each car went on one litre, each day
efficiency = df["distance_km"] / df["fuel_litres"]

# each car's usual (middle) value
usual = efficiency.groupby(df["vehicle_id"]).transform("median")

# remember which rows we are about to estimate
df["fuel_estimated"] = df["fuel_litres"].isna()

# fill the gaps: distance divided by usual km per litre
df["fuel_litres"] = df["fuel_litres"].fillna((df["distance_km"] / usual).round(1))

# new column with no gaps
df["km_per_litre"] = (df["distance_km"] / df["fuel_litres"]).round(2)

print(df.isna().sum())
print(df["fuel_estimated"].sum(), "fuel values estimated")
df.to_csv("data/fleet_clean.csv", index=False)