import csv
import os
from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    raise SystemExit("Set APIFY_TOKEN in your environment first.")

client = ApifyClient(token)

run = client.actor("miskic/google-shopping-scraper").call(
    run_input={
        "queries": ["wireless headphones"],
        "country": "us",
        "maxResults": 40,
        "maxPrice": 250,
        "minRating": 4.0,
    }
)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} products")

fields = [
    "position",
    "title",
    "price",
    "priceValue",
    "currency",
    "originalPrice",
    "discount",
    "onSale",
    "merchant",
    "rating",
    "reviewsCount",
    "delivery",
    "productUrl",
]

with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(items)

print("Saved products.csv")
