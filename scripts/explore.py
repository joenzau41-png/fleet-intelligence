import pandas as pd

df = pd.read_csv("data/fleet_data.csv")

df.info()
print(f"\nNull Values : {df.isna().sum()}")
print(f"\nDescription : {df.describe()})
print(f"Duplicated Values :{df.duplicated().sum()}")
