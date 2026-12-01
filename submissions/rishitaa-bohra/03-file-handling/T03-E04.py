import csv
from collections import defaultdict
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]
 

def read_sales(path):
    rows = []

    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["units"] = int(row["units"])
            row["unit_price"] = float(row["unit_price"])
            rows.append(row)

    return rows


def revenue_by_region(rows):
    revenue = defaultdict(float)

    for row in rows:
        revenue[row["region"]] += row["units"] * row["unit_price"]

    return {
        region: round(total, 2)
        for region, total in revenue.items()
    }


def best_product_by_units(rows):
    product_units = defaultdict(int)

    for row in rows:
        product_units[row["product"]] += row["units"]

    product, units = max(
        product_units.items(),
        key=lambda item: item[1]
    )

    return product, units


def main():
    path=BASE_DIR / "exercises/03-file-handling/data/sales.csv"
    rows = read_sales(path)

    revenues = revenue_by_region(rows)

    total_revenue = sum(revenues.values())

    for region, revenue in sorted(
        revenues.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(f"{region:<8}{revenue:>10.2f}")

    print(f"{'Total':<8}{total_revenue:>10.2f}")

    product, units = best_product_by_units(rows)
    print(f"Best seller: {product} ({units} units)")


if __name__ == "__main__":
    main()
