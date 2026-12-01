import csv
from pathlib import Path


def read_sales(path):
    with Path(path).open(newline="", encoding="utf-8") as sales_file:
        return list(csv.DictReader(sales_file))


def revenue_by_region(rows):
    totals = {}
    for row in rows:
        region = row["region"]
        revenue = int(row["units"]) * float(row["unit_price"])
        totals[region] = totals.get(region, 0) + revenue

    return {region: round(total, 2) for region, total in totals.items()}


def best_product_by_units(rows):
    units_by_product = {}
    for row in rows:
        product = row["product"]
        units_by_product[product] = (
            units_by_product.get(product, 0) + int(row["units"])
        )

    return max(units_by_product.items(), key=lambda item: item[1])


def main():
    sales_path = Path(__file__).parent / "data" / "sales.csv"
    rows = read_sales(sales_path)
    revenues = revenue_by_region(rows)

    for region, revenue in sorted(
        revenues.items(), key=lambda item: (-item[1], item[0])
    ):
        print(f"{region:<8}{revenue:>10.2f}")

    total = round(sum(revenues.values()), 2)
    print(f"{'Total':<8}{total:>10.2f}")

    product, units = best_product_by_units(rows)
    print(f"Best seller: {product} ({units} units)")


if __name__ == "__main__":
    main()
