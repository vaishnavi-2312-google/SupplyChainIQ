import csv

file_path = r"C:\Users\VAISHNAVI SHINDE\OneDrive\Documents\SupplyChainIQ\data\raw\olist\olist_products_dataset.csv"

target_ids = {
    "09ff539a621711667c43eba6a3bd8466",
    "5eb564652db742ff8f28759cd8d2652a"
}

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["product_id"] in target_ids:
            print(row)