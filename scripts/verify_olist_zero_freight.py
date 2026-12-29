import csv
from collections import defaultdict

file_path = r"C:\Users\VAISHNAVI SHINDE\OneDrive\Documents\SupplyChainIQ\data\raw\olist\olist_order_items_dataset.csv"

target_sellers = {
    "7d13fca15225358621be4086e1eb0964",
    "955fee9216a65b617aa5c0531780ce60",
    "4869f7a5dfa277a7dca6462dcf3b52b2",
    "1f50f920176fa81dab994f9023523100"
}

stats = defaultdict(lambda: {"total": 0, "zero_freight": 0})

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        seller_id = row["seller_id"]

        if seller_id in target_sellers:
            stats[seller_id]["total"] += 1

            if float(row["freight_value"]) == 0:
                stats[seller_id]["zero_freight"] += 1

for seller_id, values in stats.items():
    percentage = values["zero_freight"] * 100 / values["total"]

    print({
        "seller_id": seller_id,
        "total_items": values["total"],
        "zero_freight_items": values["zero_freight"],
        "zero_freight_percentage": round(percentage, 2)
    })