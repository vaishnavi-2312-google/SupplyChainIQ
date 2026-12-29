import csv
from pathlib import Path
from collections import Counter

file_path = Path("data/processed/final_28_day_forecast.csv")

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("FORECAST DATA VALIDATION")

print("Total records:", len(rows))
print("Unique products:", len(set(r["item_id"] for r in rows)))
print("Unique stores:", len(set(r["store_id"] for r in rows)))
print("Models:", set(r["model"] for r in rows))

print("Date range:",
      min(r["date"] for r in rows),
      "to",
      max(r["date"] for r in rows))

print("Missing values:", sum(
    1 for row in rows
    for value in row.values()
    if value is None or value.strip() == ""
))

print("Negative forecasts:", sum(
    1 for row in rows
    if float(row["forecast_sales"]) < 0
))

keys = [
    (r["date"], r["item_id"], r["store_id"])
    for r in rows
]

print("Duplicate records:", len(keys) - len(set(keys)))

print("\nPRODUCT-WISE RECORD COUNTS:")
for product, count in Counter(r["item_id"] for r in rows).items():
    print(product, count)