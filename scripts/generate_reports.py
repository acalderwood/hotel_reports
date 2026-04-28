import sqlite3
import pandas as pd
import os

DB_PATH = "hotel.db"
OUTPUT_DIR = "outputs/reports"

def run_query(conn, query, output_file):
    df = pd.read_sql_query(query, conn)
    path = os.path.join(OUTPUT_DIR, output_file)
    df.to_csv(path, index=False)
    print(f"Saved report: {path}")


def generate_reports():
    print("Generating reports...")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    # --- 1. Monthly Revenue ---
    monthly_revenue_query = """
    SELECT 
        arrival_date_year,
        arrival_date_month,
        SUM(total_revenue) AS revenue
    FROM bookings_transformed
    GROUP BY arrival_date_year, arrival_date_month
    ORDER BY arrival_date_year, arrival_date_month;
    """

    run_query(conn, monthly_revenue_query, "monthly_revenue.csv")

    # --- 2. Occupancy (Booking Count) ---
    occupancy_query = """
    SELECT 
        arrival_date_year,
        arrival_date_month,
        COUNT(*) AS total_bookings
    FROM bookings_transformed
    GROUP BY arrival_date_year, arrival_date_month;
    """

    run_query(conn, occupancy_query, "occupancy.csv")

    # --- 3. Cancellation Rate ---
    cancellation_query = """
    SELECT 
        ROUND(
            SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) * 1.0 / COUNT(*),
            4
        ) AS cancellation_rate
    FROM bookings_transformed;
    """

    run_query(conn, cancellation_query, "cancellation_rate.csv")

    # --- 4. Average Guests per Booking ---
    guests_query = """
    SELECT 
        ROUND(AVG(total_guests), 2) AS avg_guests
    FROM bookings_transformed;
    """

    run_query(conn, guests_query, "avg_guests.csv")

    # --- 5. Revenue by Hotel Type ---
    hotel_type_query = """
    SELECT 
        hotel,
        SUM(total_revenue) AS revenue
    FROM bookings_transformed
    GROUP BY hotel
    ORDER BY revenue DESC;
    """

    run_query(conn, hotel_type_query, "revenue_by_hotel.csv")

    conn.close()

    print("All reports generated.")


if __name__ == "__main__":
    generate_reports()
