import sqlite3
import pandas as pd

df = pd.read_csv("data/processed/orders_clean.csv")

conn = sqlite3.connect("data/orders.db")

df.to_sql(
    "orders",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")
print(f"Rows Loaded: {len(df)}")

conn.close()