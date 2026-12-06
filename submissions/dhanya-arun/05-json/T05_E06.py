# T05-E06 - Update data and write it back
#
# Write `apply_discount(products, tag, percent)` that returns a new list of product dictionaries (the input must not change). Products carrying the tag get their `price` reduced by `percent` percent, rounded to 2 decimals, and a new field `original_price` holding the old price. Other products stay as they are.
#
# Main program: load `data/products.json`, apply a 10 percent discount to the tag `sale`, save the whole shop object (all other fields preserved) to `output/products_discounted.json` with `indent=2`, load that file again and print: `Discounted: <n>`, one line per discounted product as `name` (left-aligned width 20), old price (right-aligned width 7, two decimals), ` -> `, new price (right-aligned width 6, two decimals), then `Original data untouched: True` and `Other fields kept: <shop> <currency>`.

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