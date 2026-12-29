import csv

CSV_PATH = (
    r"C:\Users\VAISHNAVI SHINDE\OneDrive\Documents"
    r"\SupplyChainIQ\data\raw\olist"
    r"\product_category_name_translation.csv"
)

target_categories = {
    "portateis_cozinha_e_preparadores_de_alimentos",
    "pc_gamer",
}

found = {}

with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        category = row["product_category_name"]

        if category in target_categories:
            found[category] = row["product_category_name_english"]

for category in target_categories:
    if category in found:
        print(category, "->", found[category])
    else:
        print(category, "-> NOT FOUND")