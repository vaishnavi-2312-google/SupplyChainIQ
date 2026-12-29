import csv
import psycopg2
from pathlib import Path
from getpass import getpass

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "calendar.csv"

calendar_rows = []

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        calendar_rows.append((
            row["date"],
            row["d"],
            int(row["wm_yr_wk"]),
            row["weekday"],
            int(row["month"]),
            int(row["year"]),
            row["event_name_1"] or None,
            row["event_type_1"] or None,
            row["event_name_2"] or None,
            row["event_type_2"] or None,
            int(row["snap_CA"]),
            int(row["snap_TX"]),
            int(row["snap_WI"])
        ))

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
        INSERT INTO m5.dim_date (
            date, d, wm_yr_wk, weekday, month, year,
            event_name_1, event_type_1,
            event_name_2, event_type_2,
            snap_ca, snap_tx, snap_wi
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (date) DO NOTHING;
        """,
        calendar_rows
    )

    connection.commit()

    cursor.execute("""
        SELECT COUNT(*), MIN(date), MAX(date)
        FROM m5.dim_date;
    """)

    result = cursor.fetchone()

    print("\nCALENDAR LOADING COMPLETED")
    print("Source calendar records:", len(calendar_rows))
    print("Database calendar records:", result[0])
    print("First date:", result[1])
    print("Last date:", result[2])

    cursor.close()

except Exception as error:
    if connection:
        connection.rollback()
    print("Loading failed:", error)

finally:
    if connection:
        connection.close()