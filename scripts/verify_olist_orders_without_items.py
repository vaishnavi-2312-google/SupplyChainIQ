import csv

CSV_PATH = (
    r"C:\Users\VAISHNAVI SHINDE\OneDrive\Documents"
    r"\SupplyChainIQ\data\raw\olist"
    r"\olist_order_items_dataset.csv"
)

target_ids = {
    "e04f1da1f48bf2bbffcf57b9824f76e1",
    "2ce9683175cdab7d1c95bcbb3e36f478",
    "a68ce1686d536ca72bd2dadc4b8671e5",
}

found = {order_id: 0 for order_id in target_ids}

with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        order_id = row["order_id"]

        if order_id in found:
            found[order_id] += 1

for order_id, count in found.items():
    print(order_id, "->", count, "item records")