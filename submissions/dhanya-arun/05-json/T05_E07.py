# T05-E07 - Custom JSON encoder and decoder
#
# `json.dumps` cannot handle `datetime`, `Decimal`, `set` or dataclass objects. Create:
#
# - a dataclass `Customer(name: str, vip: bool)`;
# - `class AppEncoder(json.JSONEncoder)` with a `default` method that converts `datetime` to its ISO text, `Decimal` to a string (so no precision is lost), a `set` to a sorted list, and a dataclass to a dictionary (`dataclasses.asdict`); everything else must still raise `TypeError` (call `super().default(o)`);
# - `encode(obj)` that dumps with this encoder and `sort_keys=True`;
# - `decode(text)` that uses `object_hook` to turn the `created` key back into a `datetime` and the `total` key back into a `Decimal`.
#
# Encode the record below, print the JSON text, decode it and print the type and value of `created`, `total`, `tags` and `customer`, and finally show that plain `json.dumps` fails (`Default encoder fails: <message>`).

import json
from copy import deepcopy
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

def apply_discount(products, tag, percent):
    new_products = deepcopy(products)

    for product in new_products:
        if tag in product["tags"]:
            old_price = product["price"]
            product["original_price"] = old_price
            product["price"] = round(old_price * (1 - percent / 100), 2)

    return new_products

data_path = BASE_DIR / "exercises/05-json/data/products.json"

with open(data_path, "r") as f:
    shop_data = json.load(f)

original_products = shop_data["products"]

discounted_products = apply_discount(original_products, "sale", 10)

updated_shop = dict(shop_data)
updated_shop["products"] = discounted_products

with open("products_discounted.json", "w") as f:
    json.dump(updated_shop, f, indent=2)

with open("products_discounted.json", "r") as f:
    loaded_data = json.load(f)

discounted = [
    p for p in loaded_data["products"]
    if "original_price" in p
]

print(f"Discounted: {len(discounted)}")

for product in discounted:
    print(
        f"{product['name']:<20}"
        f"{product['original_price']:>7.2f} -> "
        f"{product['price']:>6.2f}"
    )

original_untouched = all(
    "original_price" not in p
    for p in original_products
)

print(f"Original data untouched: {original_untouched}")
print(
    f"Other fields kept: "
    f"{loaded_data['shop']} {loaded_data['currency']}"
)