import csv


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
    quantity_text = row["quantity"].strip()
    price_text = row["unit_price"].strip()

    # 1. Missing fields
    if not customer:
        raise MissingFieldError(
            row_number,
            order_id,
            "customer is missing"
        )

    if not price_text:
        raise MissingFieldError(
            row_number,
            order_id,
            "unit_price is missing"
        )

    # 2. Quantity must be whole number
    try:
        quantity = int(quantity_text)

    except ValueError as exc:
        raise InvalidValueError(
            row_number,
            order_id,
            f"quantity must be a whole number (got {quantity_text!r})"
        ) from exc

    # 3. Quantity must be positive
    if quantity <= 0:
        raise InvalidValueError(
            row_number,
            order_id,
            f"quantity must be positive (got {quantity})"
        )

    # 4. Unit price must be numeric
    try:
        unit_price = float(price_text)

    except ValueError as exc:
        raise InvalidValueError(
            row_number,
            order_id,
            f"unit_price must be a number (got {price_text!r})"
        ) from exc

    # 5. Unit price must not be negative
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
                order = parse_order(row_number, row)
                orders.append(order)

            except OrderError as exc:
                errors.append(exc)

    return orders, errors


def main():
    orders, errors = process_orders("data/orders.csv")

    for error in errors:
        print(
            f"Row {error.row} "
            f"(order {error.order_id}): "
            f"{error}"
        )

    total_rows = len(orders) + len(errors)

    print(
        f"Processed {total_rows} rows: "
        f"{len(orders)} ok, "
        f"{len(errors)} failed"
    )

    total_value = sum(order["total"] for order in orders)

    print(
        f"Total value of valid orders: "
        f"{total_value:.2f}"
    )

    if errors:
        raise ExceptionGroup(
            "order errors",
            errors
        )


try:
    main()

except* MissingFieldError as group:
    print(
        f"except* MissingFieldError: "
        f"{len(group.exceptions)} errors"
    )

except* InvalidValueError as group:
    print(
        f"except* InvalidValueError: "
        f"{len(group.exceptions)} errors"
    )