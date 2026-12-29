import csv
import getpass
from pathlib import Path

import psycopg2
from psycopg2.extras import execute_batch

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = PROJECT_ROOT / "data" / "processed" / "inventory_simulation.csv"

# Database connection
password = getpass.getpass("Enter PostgreSQL password: ")

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="supplychainiq",
    user="postgres",
    password=password
)

try:
    with open(CSV_PATH, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    columns = [
        "simulation_date",
        "item_id",
        "store_id",
        "policy_name",
        "demand_units",
        "fulfilled_units",
        "unmet_demand",
        "opening_inventory",
        "ending_inventory",
        "average_inventory",
        "orders_placed",
        "holding_cost",
        "ordering_cost",
        "stockout_cost",
        "total_cost"
    ]

    insert_sql = """
        INSERT INTO m5.fact_inventory_simulation (
            simulation_date,
            item_id,
            store_id,
            policy_name,
            demand_units,
            fulfilled_units,
            unmet_demand,
            opening_inventory,
            ending_inventory,
            average_inventory,
            orders_placed,
            holding_cost,
            ordering_cost,
            stockout_cost,
            total_cost
        )
        VALUES (
            %(simulation_date)s,
            %(item_id)s,
            %(store_id)s,
            %(policy_name)s,
            %(demand_units)s,
            %(fulfilled_units)s,
            %(unmet_demand)s,
            %(opening_inventory)s,
            %(ending_inventory)s,
            %(average_inventory)s,
            %(orders_placed)s,
            %(holding_cost)s,
            %(ordering_cost)s,
            %(stockout_cost)s,
            %(total_cost)s
        )
        ON CONFLICT (
            simulation_date,
            item_id,
            store_id,
            policy_name
        )
        DO NOTHING;
    """

    with conn.cursor() as cursor:
        execute_batch(cursor, insert_sql, records, page_size=100)
        inserted_records = cursor.rowcount

        cursor.execute("""
            SELECT
                COUNT(*),
                COUNT(DISTINCT item_id),
                COUNT(DISTINCT policy_name)
            FROM m5.fact_inventory_simulation;
        """)

        total_records, products, policies = cursor.fetchone()

    conn.commit()

    print("\nINVENTORY SIMULATION LOADING COMPLETED")
    print("CSV records:", len(records))
    print("Database records:", total_records)
    print("Products:", products)
    print("Policies:", policies)

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()