# T05-E04 - Analyse nested product data
#
# `data/products.json` is an object with `shop`, `currency` and a list `products`. Each product has `id`, `name`, `price`, `tags` (list), `stock` (dict of warehouse to quantity) and `dimensions`. Write:
#
# - `stock_by_warehouse(products)` - total quantity per warehouse.
# - `names_with_tag(products, tag)` - names of products that have the tag, in file order.
# - `most_expensive(products)` - the product dictionary with the highest price.
# - `out_of_stock(products)` - list of `(product name, warehouse)` pairs where the stock is 0, in file order.
#
# Print: the header `Shop: <shop> (<currency>), <n> products`; the warehouse totals sorted by name (name left-aligned width 8, quantity right-aligned width 5); `On sale:` with the names joined by `, `; `Most expensive: <name> (<price with 2 decimals>)`; `Out of stock locations: <count>`; and `First three:` followed by the first three pairs.

import json
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

def stock_by_warehouse(products):
    totals = {}

    for product in products:
        for warehouse, qty in product["stock"].items():
            totals[warehouse] = totals.get(warehouse, 0) + qty

    return totals


def names_with_tag(products, tag):
    return [product["name"] for product in products if tag in product["tags"]]


def most_expensive(products):
    return max(products, key=lambda product: product["price"])


def out_of_stock(products):
    result = []

    for product in products:
        for warehouse, qty in product["stock"].items():
            if qty == 0:
                result.append((product["name"], warehouse))

    return result

data_path= BASE_DIR / "exercises/05-json/data/products.json"

with open(data_path, "r") as f:
    data = json.load(f)

shop = data["shop"]
currency = data["currency"]
products = data["products"]

print(f"Shop: {shop} ({currency}), {len(products)} products")

totals = stock_by_warehouse(products)
for warehouse in sorted(totals):
    print(f"{warehouse:<8}{totals[warehouse]:>5}")

on_sale = names_with_tag(products, "sale")
print(f"On sale: {', '.join(on_sale)}")

expensive = most_expensive(products)
print(f"Most expensive: {expensive['name']} ({expensive['price']:.2f})")

oos = out_of_stock(products)
print(f"Out of stock locations: {len(oos)}")
print(f"First three: {oos[:3]}")