from copy import deepcopy


def merge_inventories(a, b):
    merged = deepcopy(a)

    for item, data in b.items():
        if item in merged:
            merged[item]["qty"] += data["qty"]
            merged[item]["price"] = max(
                merged[item]["price"],
                data["price"]
            )
        else:
            merged[item] = deepcopy(data)

    return merged


def low_stock(inventory, threshold=50):
    return sorted(
        item
        for item, data in inventory.items()
        if data["qty"] < threshold
    )


def total_value(inventory):
    return round(
        sum(
            data["qty"] * data["price"]
            for data in inventory.values()
        ),
        2
    )


def main():
    warehouse_a = {
        "bolts": {"qty": 120, "price": 0.25},
        "nuts": {"qty": 80, "price": 0.10},
        "screws": {"qty": 15, "price": 0.05},
    }

    warehouse_b = {
        "nuts": {"qty": 40, "price": 0.12},
        "washers": {"qty": 200, "price": 0.02},
        "screws": {"qty": 5, "price": 0.06},
    }

    merged = merge_inventories(warehouse_a, warehouse_b)

    for item in sorted(merged):
        print(
            f"{item:<8} "
            f"qty={merged[item]['qty']:>4} "
            f"price={merged[item]['price']:.2f}"
        )

    print(f"low stock: {low_stock(merged)}")
    print(f"total value: {total_value(merged)}")
    print(f"A unchanged: {warehouse_a['nuts']['qty'] == 80}")


if __name__ == "__main__":
    main()