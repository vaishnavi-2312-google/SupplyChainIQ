
import csv
import os
import psycopg2
from getpass import getpass
from psycopg2.extras import execute_values

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "raw", "olist")

BATCH_SIZE = 5000

# Loading order respects foreign-key dependencies.
# Each tuple: (table, filename, [(database_column, csv_column), ...])

TABLE_CONFIG = [
    (
        "customers",
        "olist_customers_dataset.csv",
        [
            ("customer_id", "customer_id"),
            ("customer_unique_id", "customer_unique_id"),
            ("customer_zip_code_prefix", "customer_zip_code_prefix"),
            ("customer_city", "customer_city"),
            ("customer_state", "customer_state"),
        ],
    ),
    (
        "products",
        "olist_products_dataset.csv",
        [
            ("product_id", "product_id"),
            ("product_category_name", "product_category_name"),
            ("product_name_length", "product_name_lenght"),
            ("product_description_length", "product_description_lenght"),
            ("product_photos_qty", "product_photos_qty"),
            ("product_weight_g", "product_weight_g"),
            ("product_length_cm", "product_length_cm"),
            ("product_height_cm", "product_height_cm"),
            ("product_width_cm", "product_width_cm"),
        ],
    ),
    (
        "sellers",
        "olist_sellers_dataset.csv",
        [
            ("seller_id", "seller_id"),
            ("seller_zip_code_prefix", "seller_zip_code_prefix"),
            ("seller_city", "seller_city"),
            ("seller_state", "seller_state"),
        ],
    ),
    (
        "category_translation",
        "product_category_name_translation.csv",
        [
            ("product_category_name", "product_category_name"),
            ("product_category_name_english", "product_category_name_english"),
        ],
    ),
    (
        "geolocation",
        "olist_geolocation_dataset.csv",
        [
            ("geolocation_zip_code_prefix", "geolocation_zip_code_prefix"),
            ("geolocation_lat", "geolocation_lat"),
            ("geolocation_lng", "geolocation_lng"),
            ("geolocation_city", "geolocation_city"),
            ("geolocation_state", "geolocation_state"),
        ],
    ),
    (
        "orders",
        "olist_orders_dataset.csv",
        [
            ("order_id", "order_id"),
            ("customer_id", "customer_id"),
            ("order_status", "order_status"),
            ("order_purchase_timestamp", "order_purchase_timestamp"),
            ("order_approved_at", "order_approved_at"),
            ("order_delivered_carrier_date", "order_delivered_carrier_date"),
            ("order_delivered_customer_date", "order_delivered_customer_date"),
            ("order_estimated_delivery_date", "order_estimated_delivery_date"),
        ],
    ),
    (
        "order_items",
        "olist_order_items_dataset.csv",
        [
            ("order_id", "order_id"),
            ("order_item_id", "order_item_id"),
            ("product_id", "product_id"),
            ("seller_id", "seller_id"),
            ("shipping_limit_date", "shipping_limit_date"),
            ("price", "price"),
            ("freight_value", "freight_value"),
        ],
    ),
    (
        "payments",
        "olist_order_payments_dataset.csv",
        [
            ("order_id", "order_id"),
            ("payment_sequential", "payment_sequential"),
            ("payment_type", "payment_type"),
            ("payment_installments", "payment_installments"),
            ("payment_value", "payment_value"),
        ],
    ),
    (
        "reviews",
        "olist_order_reviews_dataset.csv",
        [
            ("review_id", "review_id"),
            ("order_id", "order_id"),
            ("review_score", "review_score"),
            ("review_comment_title", "review_comment_title"),
            ("review_comment_message", "review_comment_message"),
            ("review_creation_date", "review_creation_date"),
            ("review_answer_timestamp", "review_answer_timestamp"),
        ],
    ),
]


def load_table(cursor, table_name, filename, column_mapping):

    file_path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Source file not found: {file_path}")

    db_columns = [item[0] for item in column_mapping]
    csv_columns = [item[1] for item in column_mapping]

    columns_sql = ", ".join(f'"{col}"' for col in db_columns)

    insert_sql = f"""
        INSERT INTO olist."{table_name}" ({columns_sql})
        VALUES %s
        ON CONFLICT DO NOTHING
    """

    total_source_rows = 0
    batch = []

    print(f"\nLoading: {table_name}")

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        missing_columns = [
            col for col in csv_columns
            if col not in (reader.fieldnames or [])
        ]

        if missing_columns:
            raise ValueError(
                f"{filename} is missing columns: {missing_columns}"
            )

        for row in reader:

            values = tuple(
                row[source_col] if row[source_col] != "" else None
                for source_col in csv_columns
            )

            batch.append(values)
            total_source_rows += 1

            if len(batch) >= BATCH_SIZE:
                execute_values(
                    cursor,
                    insert_sql,
                    batch,
                    page_size=1000
                )
                batch.clear()

                if total_source_rows % 50000 == 0:
                    print(f"  Processed: {total_source_rows:,}")

        if batch:
            execute_values(
                cursor,
                insert_sql,
                batch,
                page_size=1000
            )

    cursor.execute(
        f'SELECT COUNT(*) FROM olist."{table_name}"'
    )
    database_rows = cursor.fetchone()[0]

    print(f"  CSV records: {total_source_rows:,}")
    print(f"  Database records: {database_rows:,}")

    return total_source_rows, database_rows


def main():

    connection = None

    try:
        password = getpass("Enter PostgreSQL password: ")

        connection = psycopg2.connect(
            host="localhost",
            port="5432",
            database="supplychainiq",
            user="postgres",
            password=password
        )

        connection.autocommit = False

        cursor = connection.cursor()

        print("\nPostgreSQL connection successful!")
        print("Starting Olist ETL...")

        # Safety check: all target tables should initially be empty.
        for table_name, _, _ in TABLE_CONFIG:
            cursor.execute(
                f'SELECT COUNT(*) FROM olist."{table_name}"'
            )
            existing_rows = cursor.fetchone()[0]

            if existing_rows > 0:
                raise RuntimeError(
                    f"Table olist.{table_name} already contains "
                    f"{existing_rows:,} records. "
                    "Stopping to prevent accidental duplicate loading."
                )

        results = []

        for table_name, filename, mapping in TABLE_CONFIG:
            source_count, database_count = load_table(
                cursor,
                table_name,
                filename,
                mapping
            )

            results.append(
                (table_name, source_count, database_count)
            )

        # Commit only after all 9 tables load successfully.
        connection.commit()

        print("\n" + "=" * 55)
        print("OLIST ETL LOADING COMPLETED SUCCESSFULLY")
        print("=" * 55)

        for table_name, source_count, database_count in results:
            print(
                f"{table_name:25} "
                f"CSV: {source_count:>10,} | "
                f"DB: {database_count:>10,}"
            )

        print("\nAll 9 tables loaded and committed!")

        cursor.close()

    except Exception as error:

        if connection is not None:
            connection.rollback()

        print("\nOLIST ETL FAILED")
        print("Transaction rolled back.")
        print("Error:", error)

    finally:

        if connection is not None:
            connection.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()
