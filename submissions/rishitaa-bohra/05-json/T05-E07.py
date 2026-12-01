
import json
from datetime import datetime
from decimal import Decimal
from dataclasses import dataclass, asdict, is_dataclass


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

        if is_dataclass(o) and not isinstance(o, type):
            return asdict(o)

        return super().default(o)


def encode(obj):
    return json.dumps(obj, cls=AppEncoder, sort_keys=True)


def object_decoder(obj):

    if "created" in obj and isinstance(obj["created"], str):
        obj["created"] = datetime.fromisoformat(obj["created"])

    if "total" in obj and isinstance(obj["total"], str):
        obj["total"] = Decimal(obj["total"])

    return obj


def decode(text):
    return json.loads(text, object_hook=object_decoder)


if __name__ == "__main__":

    record = {
        "id": 7,
        "created": datetime(2026, 3, 14, 9, 30, 15),
        "total": Decimal("19.99"),
        "tags": {"gift", "express"},
        "customer": Customer("Asha", True),
    }

    # Encode
    json_text = encode(record)
    print(json_text)

    # Decode
    result = decode(json_text)

    # Print types and values
    print(
        f"created: {type(result['created']).__name__} "
        f"{result['created']}"
    )

    print(
        f"total: {type(result['total']).__name__} "
        f"{result['total']}"
    )

    print(
        f"tags: {type(result['tags']).__name__} "
        f"{result['tags']}"
    )

    print(
        f"customer: {type(result['customer']).__name__} "
        f"{result['customer']}"
    )

    # Demonstrate default encoder failure
    try:
        json.dumps(record)

    except TypeError as exc:
        print(f"Default encoder fails: {exc}")
