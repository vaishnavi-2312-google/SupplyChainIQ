import csv
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

customer_file = DATA_DIR / "olist_customers_dataset.csv"
geolocation_file = DATA_DIR / "olist_geolocation_dataset.csv"

customer_zips = set()
customer_zip_counts = {}

with open(customer_file, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        zip_code = row["customer_zip_code_prefix"].strip()

        customer_zips.add(zip_code)
        customer_zip_counts[zip_code] = (
            customer_zip_counts.get(zip_code, 0) + 1
        )

geo_zips = set()

with open(geolocation_file, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        geo_zips.add(row["geolocation_zip_code_prefix"].strip())

unmatched_zips = customer_zips - geo_zips

affected_customers = sum(
    customer_zip_counts[zip_code]
    for zip_code in unmatched_zips
)

print("ORIGINAL CSV VERIFICATION")
print("-------------------------")
print("Unique customer ZIP codes:", len(customer_zips))
print("Unique geolocation ZIP codes:", len(geo_zips))
print("Unmatched ZIP codes:", len(unmatched_zips))
print("Affected customers:", affected_customers)