import csv
from pathlib import Path

file_path = Path("data/raw/olist/olist_geolocation_dataset.csv")

total = 0
outside_lat = 0
outside_lng = 0
outside_either = 0
outside_both = 0

suspicious = {}

with open(file_path, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += 1

        lat = float(row["geolocation_lat"])
        lng = float(row["geolocation_lng"])

        lat_out = lat < -34 or lat > 6
        lng_out = lng < -74 or lng > -28

        if lat_out:
            outside_lat += 1

        if lng_out:
            outside_lng += 1

        if lat_out or lng_out:
            outside_either += 1

            key = (
                row["geolocation_zip_code_prefix"],
                round(lat, 8),
                round(lng, 8),
                row["geolocation_city"],
                row["geolocation_state"]
            )

            suspicious[key] = suspicious.get(key, 0) + 1

        if lat_out and lng_out:
            outside_both += 1

print("ORIGINAL CSV BOUNDARY VERIFICATION")
print("----------------------------------")
print("Total records:", total)
print("Latitude outside:", outside_lat)
print("Longitude outside:", outside_lng)
print("Outside either:", outside_either)
print("Outside both:", outside_both)
print("Unique suspicious combinations:", len(suspicious))