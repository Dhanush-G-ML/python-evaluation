import json


def stock_by_warehouse(products):
    totals = {}

    for product in products:
        for warehouse, qty in product["stock"].items():
            totals[warehouse] = totals.get(warehouse, 0) + qty

    return totals


def names_with_tag(products, tag):
    return [
        product["name"]
        for product in products
        if tag in product["tags"]
    ]


def most_expensive(products):
    return max(products, key=lambda p: p["price"])


def out_of_stock(products):
    return [
        (product["name"], warehouse)
        for product in products
        for warehouse, qty in product["stock"].items()
        if qty == 0
    ]


def main():
    with open("data/products.json", encoding="utf-8") as f:
        shop_data = json.load(f)

    products = shop_data["products"]

    print(
        f"Shop: {shop_data['shop']} "
        f"({shop_data['currency']}), "
        f"{len(products)} products"
    )

    totals = stock_by_warehouse(products)

    for warehouse in sorted(totals):
        print(f"{warehouse:<8} {totals[warehouse]:>5}")

    sale_products = names_with_tag(products, "sale")

    print("On sale:", ", ".join(sale_products))

    expensive = most_expensive(products)

    print(
        f"Most expensive: "
        f"{expensive['name']} "
        f"({expensive['price']:.2f})"
    )

    out = out_of_stock(products)

    print(
        f"Out of stock locations: {len(out)}"
    )

    print(
        f"First three: {out[:3]}"
    )


if __name__ == "__main__":
    main()