import pandas as pd

reviews = pd.read_csv(
    "data/raw/olist/olist_order_reviews_dataset.csv"
)

duplicate_reviews = reviews[
    reviews.duplicated("review_id", keep=False)
]

print("Duplicate review records in original CSV:",
      len(duplicate_reviews))

print("Unique duplicate review IDs:",
      duplicate_reviews["review_id"].nunique())

print("\nSample duplicate review records:")
print(
    duplicate_reviews[
        duplicate_reviews["review_id"].duplicated(keep=False)
    ].head(9).to_string(index=False)
)