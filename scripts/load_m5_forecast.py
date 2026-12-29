import csv
import psycopg2
from pathlib import Path
from getpass import getpass

file_path = Path("data/processed/final_28_day_forecast.csv")

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="supplychainiq",
    user="postgres",
    password=getpass("Enter PostgreSQL password: ")
)

try:
    with conn.cursor() as cur:
        with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                cur.execute("""
                    INSERT INTO m5.fact_forecast
                    (forecast_date, item_id, store_id,
                     predicted_sales, model_name)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (forecast_date, item_id, store_id)
                    DO NOTHING
                """, (
                    row["date"],
                    row["item_id"],
                    row["store_id"],
                    float(row["forecast_sales"]),
                    row["model"]
                ))

    conn.commit()

    print("\nFORECAST LOADING COMPLETED")

    with conn.cursor() as cur:
        cur.execute("""
            SELECT COUNT(*)
            FROM m5.fact_forecast
        """)
        print("Database forecast records:", cur.fetchone()[0])

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()