# T01-E11 - Challenge: merge two nested inventories
#
# Two warehouses keep stock as nested dictionaries `{item: {"qty": int, "price": float}}`. Write:
#
# 1. `merge_inventories(a, b)` - returns a new inventory. For items in both, add the quantities and keep the higher price. Items in only one warehouse are copied. The input dictionaries must not be modified and the result must not share inner dictionaries with them.
# 2. `low_stock(inventory, threshold=50)` - sorted list of item names with quantity below the threshold.
# 3. `total_value(inventory)` - sum of `qty * price`, rounded to 2 decimals.
#
# Print each merged item sorted by name as `name` (width 8), `qty` (width 4, right-aligned) and `price` (two decimals), then the low-stock list, the total value, and whether warehouse A is unchanged (`A unchanged: True`).

from copy import deepcopy


def merge_inventories(a, b):
    merged = deepcopy(a)

    for item, details in b.items():
        if item in merged:
            merged[item]["qty"] += details["qty"]
            merged[item]["price"] = max(merged[item]["price"], details["price"])
        else:
            merged[item] = deepcopy(details)

    return merged


def low_stock(inventory, threshold=50):
    return sorted(
        item for item, details in inventory.items() if details["qty"] < threshold
    )


def total_value(inventory):
    return round(
        sum(details["qty"] * details["price"] for details in inventory.values()),
        2,
    )


if __name__ == "__main__":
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
    original_a = deepcopy(warehouse_a)

    merged = merge_inventories(warehouse_a, warehouse_b)
    for item in sorted(merged):
        details = merged[item]
        print(f"{item:<8} qty={details['qty']:>4} price={details['price']:.2f}")

    print("low stock:", low_stock(merged))
    print("total value:", total_value(merged))
    print("A unchanged:", warehouse_a == original_a)
