import pandas as pd
import sqlite3

df = pd.read_csv("data/raw/hotel_bookings.csv")

# Basic cleaning
df.columns = df.columns.str.lower().str.replace(" ", "_")

conn = sqlite3.connect("hotel.db")
df.to_sql("bookings", conn, if_exists="replace", index=False)
