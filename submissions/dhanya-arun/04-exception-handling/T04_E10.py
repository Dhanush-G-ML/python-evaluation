# T04-E10 - Challenge: robust order processor
#
# `data/orders.csv` has columns `order_id,customer,quantity,unit_price`, and some rows are bad. Build an order processor.
#
# 1. Exceptions: `OrderError(Exception)` with attributes `row` (data row number, starting at 1) and `order_id`; subclasses `MissingFieldError` and `InvalidValueError`.
# 2. `parse_order(row_number, row)` returns a dictionary `order_id, customer, quantity, unit_price, total` (total rounded to 2 decimals). Checks in this order: empty `customer` or empty `unit_price` raise `MissingFieldError` with the messages `customer is missing` / `unit_price is missing`. Then `quantity` must be a whole number (`quantity must be a whole number (got 'two')`) and positive (`quantity must be positive (got 0)`); then `unit_price` must be a number (`unit_price must be a number (got 'abc')`) and not negative (`unit_price must not be negative (got -5.0)`). Use `raise ... from exc` when you convert a `ValueError` into your own exception.
# 3. `process_orders(path)` returns `(orders, errors)`; a bad row must not stop the processing of the other rows.
# 4. Main program: print `Row <n> (order <id>): <message>` for each error, then `Processed <n> rows: <ok> ok, <bad> failed`, then `Total value of valid orders: <value>` (two decimals). If there are errors, raise `ExceptionGroup("order errors", errors)` and handle it with two `except*` clauses, printing `except* MissingFieldError: <n> errors` and `except* InvalidValueError: <n> errors`.

import csv
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

class OrderError(Exception):
    def __init__(self, row, order_id, message):
        super().__init__(message)
        self.row = row
        self.order_id = order_id

class MissingFieldError(OrderError):
    pass


class InvalidValueError(OrderError):
    pass


def parse_order(row_number, row):
    order_id = row["order_id"]

    customer = row["customer"].strip()
    if not customer:
        raise MissingFieldError(
            row_number,
            order_id,
            "customer is missing"
        )

    unit_price_text = row["unit_price"].strip()
    if not unit_price_text:
        raise MissingFieldError(
            row_number,
            order_id,
            "unit_price is missing"
        )

    quantity_text = row["quantity"].strip()

    try:
        quantity = int(quantity_text)
    except ValueError as exc:
        raise InvalidValueError(
            row_number,
            order_id,
            f"quantity must be a whole number (got '{quantity_text}')"
        ) from exc

    if quantity <= 0:
        raise InvalidValueError(
            row_number,
            order_id,
            f"quantity must be positive (got {quantity})"
        )

    try:
        unit_price = float(unit_price_text)
    except ValueError as exc:
        raise InvalidValueError(
            row_number,
            order_id,
            f"unit_price must be a number (got '{unit_price_text}')"
        ) from exc

    if unit_price < 0:
        raise InvalidValueError(
            row_number,
            order_id,
            f"unit_price must not be negative (got {unit_price})"
        )

    total = round(quantity * unit_price, 2)

    return {
        "order_id": order_id,
        "customer": customer,
        "quantity": quantity,
        "unit_price": unit_price,
        "total": total,
    }


def process_orders(path):
    orders = []
    errors = []

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row_number, row in enumerate(reader, start=1):
            try:
                orders.append(parse_order(row_number, row))
            except OrderError as e:
                errors.append(e)

    return orders, errors


def main():
    data_path = BASE_DIR / "exercises/04-exception-handling/data/orders.csv"
    orders, errors = process_orders(data_path)


    for error in errors:
        print(
            f"Row {error.row} (order {error.order_id}): {error}"
        )

    total_rows = len(orders) + len(errors)

    print(
        f"Processed {total_rows} rows: "
        f"{len(orders)} ok, {len(errors)} failed"
    )

    total_value = sum(order["total"] for order in orders)
    print(
        f"Total value of valid orders: {total_value:.2f}"
    )

    if errors:
        raise ExceptionGroup("order errors", errors)


try:
    main()

except* MissingFieldError as eg:
    print(
        f"except* MissingFieldError: {len(eg.exceptions)} errors"
    )

except* InvalidValueError as eg:
    print(
        f"except* InvalidValueError: {len(eg.exceptions)} errors"
    )