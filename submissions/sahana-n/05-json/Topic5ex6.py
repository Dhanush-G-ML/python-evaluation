import json
import copy
from pathlib import Path


def apply_discount(products, tag, percent):
    new_products = copy.deepcopy(products)

    for product in new_products:
        if tag in product["tags"]:
            original_price = product["price"]

            product["original_price"] = original_price
            product["price"] = round(
                original_price * (100 - percent) / 100,
                2,
            )

    return new_products


def main():
    with open("data/products.json", encoding="utf-8") as f:
        shop = json.load(f)

    original_products = shop["products"]

    discounted_products = apply_discount(
        original_products,
        "sale",
        10,
    )

    # Create a new shop object with updated products
    discounted_shop = dict(
        shop,
        products=discounted_products,
    )

    Path("output").mkdir(exist_ok=True)

    output_file = "output/products_discounted.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(
            discounted_shop,
            f,
            indent=2,
            ensure_ascii=False,
        )

    with open(output_file, encoding="utf-8") as f:
        loaded_shop = json.load(f)

    discounted = [
        p
        for p in loaded_shop["products"]
        if "original_price" in p
    ]

    print(f"Discounted: {len(discounted)}")

    for product in discounted:
        print(
            f"{product['name']:<20} "
            f"{product['original_price']:>7.2f} "
            f"-> "
            f"{product['price']:>6.2f}"
        )

    # Verify original data wasn't modified
    untouched = all(
        "original_price" not in p
        for p in original_products
    )

    print(f"Original data untouched: {untouched}")

    print(
        "Other fields kept:",
        loaded_shop["shop"],
        loaded_shop["currency"],
    )


if __name__ == "__main__":
    main()