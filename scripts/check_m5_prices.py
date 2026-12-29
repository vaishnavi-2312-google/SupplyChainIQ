import csv
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "sell_prices.csv"

total_records = 0
missing_values = 0
negative_prices = 0
min_price = float("inf")
max_price = float("-inf")

with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_records += 1

        if not all(row.values()):
            missing_values += 1

        price = float(row["sell_price"])

        if price < 0:
            negative_prices += 1

        min_price = min(min_price, price)
        max_price = max(max_price, price)

print("M5 PRICE DATA VALIDATION")
print("------------------------")
print("Total records:", total_records)
print("Missing rows:", missing_values)
print("Negative prices:", negative_prices)
print("Minimum price:", min_price)
print("Maximum price:", max_price)