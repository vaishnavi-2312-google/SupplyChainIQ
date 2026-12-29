import csv
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

seller_file = DATA_DIR / "olist_sellers_dataset.csv"
geo_file = DATA_DIR / "olist_geolocation_dataset.csv"

seller_zips = set()
seller_zip_counts = {}

with open(seller_file, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        zip_code = row["seller_zip_code_prefix"].strip()
        seller_zips.add(zip_code)
        seller_zip_counts[zip_code] = (
            seller_zip_counts.get(zip_code, 0) + 1
        )

geo_zips = set()

with open(geo_file, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        geo_zips.add(row["geolocation_zip_code_prefix"].strip())

unmatched_zips = seller_zips - geo_zips

affected_sellers = sum(
    seller_zip_counts[z] for z in unmatched_zips
)

print("ORIGINAL CSV VERIFICATION")
print("-------------------------")
print("Unique seller ZIP codes:", len(seller_zips))
print("Unmatched ZIP codes:", len(unmatched_zips))
print("Affected sellers:", affected_sellers)