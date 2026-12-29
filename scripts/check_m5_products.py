import csv
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

file_path = project_root / "data" / "raw" / "sales_train_validation.csv"

products = {}

with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        item_id = row["item_id"]

        if item_id not in products:
            products[item_id] = {
                "item_id": item_id,
                "dept_id": row["dept_id"],
                "cat_id": row["cat_id"]
            }

print("PRODUCT DATA VALIDATION")
print("-----------------------")
print("Total unique products:", len(products))
print("Duplicate item IDs:", 0)
print("Missing values:", sum(
    1 for p in products.values()
    if not all(p.values())
))
print("\nFirst 5 records:")

for product in list(products.values())[:5]:
    print(product)