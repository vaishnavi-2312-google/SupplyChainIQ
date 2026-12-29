import pandas as pd

geo = pd.read_csv(
    "data/raw/olist/olist_geolocation_dataset.csv",
    dtype={
        "geolocation_zip_code_prefix": str
    }
)

geo["geolocation_lat"] = pd.to_numeric(
    geo["geolocation_lat"]
).round(8)

geo["geolocation_lng"] = pd.to_numeric(
    geo["geolocation_lng"]
).round(8)

columns = [
    "geolocation_zip_code_prefix",
    "geolocation_lat",
    "geolocation_lng",
    "geolocation_city",
    "geolocation_state"
]

duplicate_geo = geo[
    geo.duplicated(subset=columns, keep=False)
]

grouped = duplicate_geo.groupby(columns).size()

print("Total records in duplicate groups:", len(duplicate_geo))
print("Unique duplicate combinations:", len(grouped))
print("Excess duplicate records:",
      len(geo) - geo.drop_duplicates(subset=columns).shape[0])

print("\nTop 10 duplicate combinations:")
print(grouped.sort_values(ascending=False).head(10))