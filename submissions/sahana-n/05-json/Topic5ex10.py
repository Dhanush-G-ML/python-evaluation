import copy
import json
from pathlib import Path


def flatten(data):
    flat = {}
    if not data:
        return flat

    def visit(value, prefix):
        if isinstance(value, dict) and value:
            for key, child in value.items():
                child_key = f"{prefix}.{key}" if prefix else key
                visit(child, child_key)
        else:
            flat[prefix] = value

    visit(data, "")
    return flat


def unflatten(flat):
    result = {}

    for dotted_key, value in flat.items():
        parts = dotted_key.split(".")
        node = result

        for part in parts[:-1]:
            node = node.setdefault(part, {})

        node[parts[-1]] = value

    return result


def diff(old, new):
    old_flat = flatten(old)
    new_flat = flatten(new)
    old_keys = old_flat.keys()
    new_keys = new_flat.keys()

    return {
        "added": {
            key: new_flat[key]
            for key in sorted(new_keys - old_keys)
        },
        "removed": {
            key: old_flat[key]
            for key in sorted(old_keys - new_keys)
        },
        "changed": {
            key: (old_flat[key], new_flat[key])
            for key in sorted(old_keys & new_keys)
            if old_flat[key] != new_flat[key]
        },
    }


def deep_merge(base, override):
    merged = {}

    for key in base.keys() | override.keys():
        if key in base and key in override:
            if isinstance(base[key], dict) and isinstance(override[key], dict):
                merged[key] = deep_merge(base[key], override[key])
            else:
                merged[key] = copy.deepcopy(override[key])
        elif key in override:
            merged[key] = copy.deepcopy(override[key])
        else:
            merged[key] = copy.deepcopy(base[key])

    return merged


def main():
    data_dir = Path(__file__).parent / "data"

    with open(data_dir / "config.json", encoding="utf-8-sig") as file:
        v1 = json.load(file)

    with open(data_dir / "config_v2.json", encoding="utf-8-sig") as file:
        v2 = json.load(file)

    original_v1 = copy.deepcopy(v1)
    flat_v1 = flatten(v1)
    print(f"Flat keys: {len(flat_v1)}")
    print(f"server.timeouts.read -> {json.dumps(flat_v1['server.timeouts.read'])}")
    print(f"Round trip ok: {unflatten(flat_v1) == v1}")

    changes = diff(v1, v2)
    for key, value in changes["added"].items():
        print(f"added   {key} = {json.dumps(value)}")

    for key, value in changes["removed"].items():
        print(f"removed {key} (was {json.dumps(value)})")

    for key, (old_value, new_value) in changes["changed"].items():
        print(
            f"changed {key}: {json.dumps(old_value)} -> "
            f"{json.dumps(new_value)}"
        )

    override = {
        "server": {"port": 9090, "timeouts": {"read": 60}},
        "features": {"signup": False},
    }
    merged = deep_merge(v1, override)
    print(f"merged server: {json.dumps(merged['server'], sort_keys=True)}")
    print(f"merged features: {json.dumps(merged['features'], sort_keys=True)}")
    print(f"v1 unchanged: {v1 == original_v1}")


if __name__ == "__main__":
    main()
