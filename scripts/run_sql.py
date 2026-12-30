import sqlite3
import pandas as pd

db = sqlite3.connect("data/fleet.db")      # our small database
df = pd.read_csv("data/fleet_clean.csv")
df.to_sql("trips", db, if_exists="replace", index=False)

with open("sql/queries.sql") as file:
    queries = file.read().split(";")       # one question at a time

for query in queries:
    if query.strip():                      # skip empty bits
        print(pd.read_sql_query(query, db).to_string(index=False))
        print()

db.close()