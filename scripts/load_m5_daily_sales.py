import csv
import gzip
import io
import psycopg2

from pathlib import Path
from getpass import getpass

project_root = Path(__file__).resolve().parent.parent

file_path = (
    project_root
    / "data"
    / "processed"
    / "sales_daily_long.csv.gz"
)

CHUNK_SIZE = 50000

connection = None
total_processed = 0
total_inserted = 0

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="supplychainiq",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TEMP TABLE sales_stage (
            date DATE,
            item_id VARCHAR(50),
            store_id VARCHAR(20),
            sales INTEGER
        ) ON COMMIT PRESERVE ROWS;
    """)

    connection.commit()

    with gzip.open(
        file_path,
        "rt",
        encoding="utf-8",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        batch = []

        for row in reader:

            batch.append((
                row["date"],
                row["item_id"],
                row["store_id"],
                int(row["sales"])
            ))

            if len(batch) >= CHUNK_SIZE:

                buffer = io.StringIO()
                writer = csv.writer(buffer)
                writer.writerows(batch)
                buffer.seek(0)

                cursor.execute("TRUNCATE sales_stage")

                cursor.copy_expert(
                    """
                    COPY sales_stage
                    (date, item_id, store_id, sales)
                    FROM STDIN WITH (FORMAT CSV)
                    """,
                    buffer
                )

                cursor.execute("""
                    INSERT INTO m5.fact_daily_sales
                    (date, item_id, store_id, sales)
                    SELECT date, item_id, store_id, sales
                    FROM sales_stage
                    ON CONFLICT (date, item_id, store_id)
                    DO NOTHING;
                """)

                inserted = cursor.rowcount

                connection.commit()

                total_processed += len(batch)
                total_inserted += inserted

                print(
                    f"Processed: {total_processed:,} | "
                    f"Inserted: {total_inserted:,}",
                    flush=True
                )

                batch.clear()

        if batch:

            buffer = io.StringIO()
            writer = csv.writer(buffer)
            writer.writerows(batch)
            buffer.seek(0)

            cursor.execute("TRUNCATE sales_stage")

            cursor.copy_expert(
                """
                COPY sales_stage
                (date, item_id, store_id, sales)
                FROM STDIN WITH (FORMAT CSV)
                """,
                buffer
            )

            cursor.execute("""
                INSERT INTO m5.fact_daily_sales
                (date, item_id, store_id, sales)
                SELECT date, item_id, store_id, sales
                FROM sales_stage
                ON CONFLICT (date, item_id, store_id)
                DO NOTHING;
            """)

            inserted = cursor.rowcount
            connection.commit()

            total_processed += len(batch)
            total_inserted += inserted

    cursor.execute("""
        SELECT COUNT(*)
        FROM m5.fact_daily_sales;
    """)

    database_count = cursor.fetchone()[0]

    print("\nDAILY SALES LOADING COMPLETED")
    print("Total processed:", total_processed)
    print("New records inserted:", total_inserted)
    print("Records in PostgreSQL:", database_count)

    cursor.close()

except KeyboardInterrupt:
    if connection:
        connection.rollback()

    print("\nLoading interrupted.")
    print("Previously committed batches remain saved.")

except Exception as error:
    if connection:
        connection.rollback()

    print("\nLoading failed:", error)

finally:
    if connection:
        connection.close()