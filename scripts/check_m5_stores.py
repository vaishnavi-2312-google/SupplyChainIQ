import csv
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "sales_train_validation.csv"

stores = {}

with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        store_id = row["store_id"]
        state_id = row["state_id"]

        stores[store_id] = state_id

print("STORE DATA VALIDATION")
print("---------------------")
print("Total unique stores:", len(stores))
print("Missing values:", sum(
    1 for store, state in stores.items()
    if not store or not state
))

print("\nStore Details:")
for store, state in sorted(stores.items()):
    print(store, "-", state)