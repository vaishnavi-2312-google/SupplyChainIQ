import csv
import psycopg2
from pathlib import Path
from getpass import getpass

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "sell_prices.csv"

CHUNK_SIZE = 50000

connection = None
total_loaded = 0

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="supplychainiq",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    cursor = connection.cursor()

    with open(file_path, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)
        batch = []

        for row in reader:
            batch.append((
                row["store_id"],
                row["item_id"],
                int(row["wm_yr_wk"]),
                float(row["sell_price"])
            ))

            if len(batch) >= CHUNK_SIZE:
                cursor.executemany(
                    """
                    INSERT INTO m5.fact_weekly_price
                    (store_id, item_id, wm_yr_wk, sell_price)
                    VALUES (%s, %s, %s, %s)
                    """,
                    batch
                )

                connection.commit()
                total_loaded += len(batch)

                print(f"Loaded: {total_loaded:,} records")

                batch.clear()

        if batch:
            cursor.executemany(
                """
                INSERT INTO m5.fact_weekly_price
                (store_id, item_id, wm_yr_wk, sell_price)
                VALUES (%s, %s, %s, %s)
                """,
                batch
            )

            connection.commit()
            total_loaded += len(batch)

    print("\nWEEKLY PRICE LOADING COMPLETED")
    print("Total loaded:", total_loaded)

    cursor.close()

except Exception as error:
    if connection:
        connection.rollback()

    print("Loading failed:", error)

finally:
    if connection:
        connection.close()