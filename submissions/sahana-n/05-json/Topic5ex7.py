import json
from dataclasses import dataclass, asdict, is_dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class Customer:
    name: str
    vip: bool


class AppEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, datetime):
            return o.isoformat()

        if isinstance(o, Decimal):
            return str(o)

        if isinstance(o, set):
            return sorted(o)

        if is_dataclass(o):
            return asdict(o)

        return super().default(o)


def encode(obj):
    return json.dumps(
        obj,
        cls=AppEncoder,
        sort_keys=True,
    )


def object_hook(obj):
    if "created" in obj:
        obj["created"] = datetime.fromisoformat(obj["created"])

    if "total" in obj:
        obj["total"] = Decimal(obj["total"])

    return obj


def decode(text):
    return json.loads(
        text,
        object_hook=object_hook,
    )


def main():
    record = {
        "id": 7,
        "created": datetime(2026, 3, 14, 9, 30, 15),
        "total": Decimal("19.99"),
        "tags": {"gift", "express"},
        "customer": Customer("Asha", True),
    }

    text = encode(record)

    print(text)

    decoded = decode(text)

    print(
        f"created: {type(decoded['created']).__name__} "
        f"{decoded['created']}"
    )

    print(
        f"total: {type(decoded['total']).__name__} "
        f"{decoded['total']}"
    )

    print(
        f"tags: {type(decoded['tags']).__name__} "
        f"{decoded['tags']}"
    )

    print(
        f"customer: {type(decoded['customer']).__name__} "
        f"{decoded['customer']}"
    )

    try:
        json.dumps(record)

    except TypeError as exc:
        print(f"Default encoder fails: {exc}")


if __name__ == "__main__":
    main()