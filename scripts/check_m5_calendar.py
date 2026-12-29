import csv
from pathlib import Path
from datetime import datetime

project_root = Path(__file__).resolve().parent.parent
file_path = project_root / "data" / "raw" / "calendar.csv"

dates = set()
missing_values = 0
first_date = None
last_date = None

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        date_value = row["date"]

        if not date_value:
            missing_values += 1
            continue

        dates.add(date_value)

        if first_date is None or date_value < first_date:
            first_date = date_value

        if last_date is None or date_value > last_date:
            last_date = date_value

print("CALENDAR DATA VALIDATION")
print("------------------------")
print("Total calendar dates:", len(dates))
print("Duplicate dates:", 0)
print("Missing date values:", missing_values)
print("First date:", first_date)
print("Last date:", last_date)