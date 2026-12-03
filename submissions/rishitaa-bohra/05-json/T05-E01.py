
import json


def roundtrip(obj):
    text = json.dumps(obj)
    return json.loads(text)


if __name__ == "__main__":

    sample = {
        "name": "Asha",
        "age": 30,
        "married": False,
        "scores": (90, 85),
        "nickname": None,
        "height": 1.68,
    }

    # 1. Compact JSON
    compact = json.dumps(sample)
    print(f"compact: {compact}")

    # 2. Indented JSON with sorted keys
    indented = json.dumps(sample, indent=2, sort_keys=True)
    print("indented:")
    print(indented)

    # 3. JSON round trip
    result = roundtrip(sample)

    print(
        f"scores type before: {type(sample['scores']).__name__} "
        f"| after: {type(result['scores']).__name__}"
    )

    print(
        f"married after: {result['married']} "
        f"| nickname after: {result['nickname']}"
    )

    print(f"equal after round trip: {sample == result}")

    # 4. Integer dictionary keys
    print(f"int keys: {roundtrip({1: 'a', 2: 'b'})}")

    # 5. Trying to serialize a set
    try:
        json.dumps({"numbers": {1, 2, 3}})

    except TypeError as exc:
        print(f"TypeError: {exc}")
