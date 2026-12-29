import csv
import psycopg2
from pathlib import Path
from getpass import getpass

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "sales_train_validation.csv"

products = {}

with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        item_id = row["item_id"]

        if item_id not in products:
            products[item_id] = (
                item_id,
                row["dept_id"],
                row["cat_id"]
            )

connection = None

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
        INSERT INTO m5.dim_product (item_id, dept_id, cat_id)
        VALUES (%s, %s, %s)
        ON CONFLICT (item_id) DO NOTHING;
        """,
        list(products.values())
    )

    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM m5.dim_product;")
    count = cursor.fetchone()[0]

    print("PRODUCT LOADING COMPLETED")
    print("Unique source products:", len(products))
    print("Products in PostgreSQL:", count)

    cursor.close()

except Exception as error:
    if connection:
        connection.rollback()
    print("Loading failed:", error)

finally:
    if connection:
        connection.close()