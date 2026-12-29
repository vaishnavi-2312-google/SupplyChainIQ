import csv
from pathlib import Path

file_path = Path("data/raw/olist/olist_geolocation_dataset.csv")

targets = {
    ("71901", -15.83150740, -48.01706117),
    ("71925", -15.84195042, -48.02139907),
    ("28950", -22.77237900, -41.93094050),
}

results = {target: {} for target in targets}

with open(file_path, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        zip_code = row["geolocation_zip_code_prefix"].strip()

        try:
            lat = round(float(row["geolocation_lat"]), 8)
            lng = round(float(row["geolocation_lng"]), 8)
        except (ValueError, TypeError):
            continue

        for target in targets:
            if (zip_code, lat, lng) == target:
                city = row["geolocation_city"].strip()
                results[target][city] = results[target].get(city, 0) + 1

print("ROUNDED COORDINATE VERIFICATION")
print("--------------------------------")

for target, cities in results.items():
    print(f"\nZIP: {target[0]}")
    print("Coordinates:", target[1], target[2])
    print("City names and record counts:")

    for city, count in sorted(cities.items()):
        print(f"{city}: {count}")

    print("Number of city names:", len(cities))