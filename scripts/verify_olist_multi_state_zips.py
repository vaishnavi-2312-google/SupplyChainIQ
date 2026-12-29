import csv
from pathlib import Path
from collections import Counter, defaultdict

file_path = Path("data/raw/olist/olist_geolocation_dataset.csv")

target_zips = {
    "79750", "04011", "21550", "80630",
    "78557", "23056", "72915", "02116"
}

results = defaultdict(Counter)

with open(file_path, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        zip_code = row["geolocation_zip_code_prefix"].strip()

        if zip_code in target_zips:
            key = (
                row["geolocation_state"].strip(),
                row["geolocation_city"].strip(),
                round(float(row["geolocation_lat"]), 8),
                round(float(row["geolocation_lng"]), 8)
            )
            results[zip_code][key] += 1

from math import radians, sin, cos, sqrt, atan2

print("ANOMALOUS ZIP COORDINATE DISTANCE CHECK")
print("--------------------------------------")

for zip_code in sorted(target_zips):
    state_counts = Counter()

    for (state, city, lat, lng), count in results[zip_code].items():
        state_counts[state] += count

    dominant_state = state_counts.most_common(1)[0][0]

    dominant_records = [
        (lat, lng, count)
        for (state, city, lat, lng), count in results[zip_code].items()
        if state == dominant_state
    ]

    total = sum(count for lat, lng, count in dominant_records)

    avg_lat = sum(lat * count for lat, lng, count in dominant_records) / total
    avg_lng = sum(lng * count for lat, lng, count in dominant_records) / total

    for (state, city, lat, lng), count in results[zip_code].items():
        if state != dominant_state:
            lat1, lon1 = radians(avg_lat), radians(avg_lng)
            lat2, lon2 = radians(lat), radians(lng)

            dlat = lat2 - lat1
            dlon = lon2 - lon1

            a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
            distance = 6371 * 2 * atan2(sqrt(a), sqrt(1 - a))

            print(
                zip_code,
                "Wrong state:", state,
                "City:", city,
                "Distance from dominant cluster:", round(distance, 2), "km"
            )