import sqlite3
import pandas as pd

DB_PATH = "hotel.db"

def transform_data():
    print("Starting data transformation...")

    conn = sqlite3.connect(DB_PATH)

    # Load raw data
    df = pd.read_sql_query("SELECT * FROM bookings", conn)

    # --- Data Cleaning ---
    df.fillna({
        "children": 0,
        "country": "Unknown"
    }, inplace=True)

    # --- Derived Columns (simulate business logic) ---
    df["total_guests"] = df["adults"] + df["children"] + df["babies"]

    df["stay_length"] = (
        df["stays_in_weekend_nights"] +
        df["stays_in_week_nights"]
    )

    df["total_revenue"] = df["adr"] * df["stay_length"]

    # --- Date normalization ---
    df["arrival_date"] = pd.to_datetime(
        df["arrival_date_year"].astype(str) + "-" +
        df["arrival_date_month"] + "-" +
        df["arrival_date_day_of_month"].astype(str),
        errors="coerce"
    )

    # Drop bad rows if needed
    df = df[df["arrival_date"].notnull()]

    # --- Save transformed table ---
    df.to_sql("bookings_transformed", conn, if_exists="replace", index=False)

    conn.close()

    print("Data transformation complete.")


if __name__ == "__main__":
    transform_data()
