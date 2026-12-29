import csv
import gzip
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

file_path = (
    project_root
    / "data"
    / "processed"
    / "sales_daily_long.csv.gz"
)

with gzip.open(
    file_path,
    "rt",
    encoding="utf-8",
    newline=""
) as file:

    reader = csv.DictReader(file)

    print("M5 DAILY SALES FILE VALIDATION")
    print("--------------------------------")

    print("Columns:")
    print(reader.fieldnames)

    print("\nFirst 3 records:")

    for i, row in enumerate(reader):
        print(row)

        if i == 2:
            break