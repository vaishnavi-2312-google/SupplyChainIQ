import csv

file_path = r"C:\Users\VAISHNAVI SHINDE\OneDrive\Documents\SupplyChainIQ\data\raw\olist\olist_order_payments_dataset.csv"

target_orders = {
    "00b1cb0320190ca0daa2c88b35206009",
    "45ed6e85398a87c253db47c2d9f48216",
    "4637ca194b6387e2d538dc89b124b0ee",
    "6ccb433e00daae1283ccc956189c82ae",
    "8bcbe01d44d147f901cd3192671144db",
    "b23878b3e8eb4d25a158f57d96331b18",
    "c8c528189310eaa44a745b8d9d26908b",
    "fa65dad1b0e818e3ccc5cb0e39231352"
}

matched_records = 0

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if (
            row["order_id"] in target_orders
            and float(row["payment_value"] or 0) <= 0
        ):
            print(row)
            matched_records += 1

print("\nTotal matching records:", matched_records)