import csv
import psycopg2
from pathlib import Path
from getpass import getpass

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "sales_train_validation.csv"

stores = {}

with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        stores[row["store_id"]] = row["state_id"]

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="supplychainiq",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    cursor = connection.cursor()

    cursor.executemany(
        """
        INSERT INTO m5.dim_store (store_id, state_id)
        VALUES (%s, %s)
        ON CONFLICT (store_id) DO NOTHING;
        """,
        list(stores.items())
    )

    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM m5.dim_store;")
    count = cursor.fetchone()[0]

    print("STORE LOADING COMPLETED")
    print("Unique source stores:", len(stores))
    print("Stores in PostgreSQL:", count)

    cursor.close()
    connection.close()

except Exception as error:
    print("Loading failed:", error)