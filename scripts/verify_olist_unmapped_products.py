import csv

CSV_PATH = (
    r"C:\Users\VAISHNAVI SHINDE\OneDrive\Documents"
    r"\SupplyChainIQ\data\raw\olist"
    r"\olist_products_dataset.csv"
)

target_categories = {
    "pc_gamer",
    "portateis_cozinha_e_preparadores_de_alimentos",
}

matched = 0

with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["product_category_name"] in target_categories:
            matched += 1
            print(
                row["product_id"],
                "->",
                row["product_category_name"]
            )

print("\nTotal matching source records:", matched)