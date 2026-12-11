# T05-E10 - Challenge: flatten, diff and deep-merge configuration files
#
# Write four functions for nested dictionaries (lists and empty dictionaries are treated as plain values):
#
# - `flatten(data)` - one-level dictionary with dotted keys, for example `{"a": {"b": 1}}` becomes `{"a.b": 1}`.
# - `unflatten(flat)` - the reverse.
# - `diff(old, new)` - compare two nested dictionaries through their flattened form and return `{"added": {key: value}, "removed": {key: old_value}, "changed": {key: (old, new)}}` with keys sorted.
# - `deep_merge(base, override)` - new dictionary; nested dictionaries are merged recursively, any other value in `override` replaces the one in `base`; neither input may be changed.
#
# Main program with `data/config.json` (v1) and `data/config_v2.json` (v2): print `Flat keys: <n>`, the flat value of `server.timeouts.read`, `Round trip ok: <bool>` (`unflatten(flatten(v1)) == v1`), the diff as lines `added   <key> = <json value>`, `removed <key> (was <json value>)` and `changed <key>: <old json> -> <new json>` (added first, then removed, then changed), then merge `{"server": {"port": 9090, "timeouts": {"read": 60}}, "features": {"signup": False}}` into v1 and print `merged server:` and `merged features:` as JSON with sorted keys, and `v1 unchanged: <bool>`.

import copy
import json

from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]
 
 
def flatten(data, parent_key="", sep="."):
    items = {}
    for k, v in data.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else str(k)
        # Treat empty dicts and non-dict types (including lists) as plain values
        if isinstance(v, dict) and v:
            items.update(flatten(v, new_key, sep=sep))
        else:
            items[new_key] = v
    return items
 
 
def unflatten(flat, sep="."):

    result = {}
    for flat_key, value in flat.items():
        parts = flat_key.split(sep)
        current = result

        for part in parts[:-1]:
            if part not in current or not isinstance(current[part], dict):
                current[part] = {}
            current = current[part]
        current[parts[-1]] = copy.deepcopy(value)
    return result
 
 
def diff(old, new):
    flat_old = flatten(old)
    flat_new = flatten(new)
 
    old_keys = set(flat_old.keys())
    new_keys = set(flat_new.keys())
 
    added = {k: flat_new[k] for k in sorted(new_keys - old_keys)}
    removed = {k: flat_old[k] for k in sorted(old_keys - new_keys)}
    changed = {
        k: (flat_old[k], flat_new[k])
        for k in sorted(old_keys & new_keys)
        if flat_old[k] != flat_new[k]
    }
 
    return {
        "added": added,
        "removed": removed,
        "changed": changed,
    }
 
 
def deep_merge(base, override):
    result = copy.deepcopy(base)
    for k, v in override.items():
        if (
            k in result
            and isinstance(result[k], dict)
            and isinstance(v, dict)
            and result[k]
            and v
        ):
            result[k] = deep_merge(result[k], v)
        else:
            result[k] = copy.deepcopy(v)
    return result
 
 
def main():
    data_path = BASE_DIR / "exercises/05-json/data/config.json"
    with open(data_path, "r", encoding="utf-8") as f:
        v1 = json.load(f)
     
    data_path2 = BASE_DIR / "exercises/05-json/data/config_v2.json"
    with open(data_path2, "r", encoding="utf-8") as f:
        v2 = json.load(f)
 
    v1_snapshot = copy.deepcopy(v1)
 
    flat_v1 = flatten(v1)
    print(f"Flat keys: {len(flat_v1)}")
    print(f"server.timeouts.read: {flat_v1.get('server.timeouts.read')}")
    print(f"Round trip ok: {unflatten(flat_v1) == v1}")
 
    differences = diff(v1, v2)
    for k, val in differences["added"].items():
        print(f"added {k} {json.dumps(val)}")
    for k, old_val in differences["removed"].items():
        print(f"removed {k} (was {json.dumps(old_val)})")
    for k, (old_val, new_val) in differences["changed"].items():
        print(f"changed {k}: {json.dumps(old_val)} -> {json.dumps(new_val)}")
 
    override_cfg = {
        "server": {"port": 9090, "timeouts": {"read": 60}},
        "features": {"signup": False},
    }
    merged = deep_merge(v1, override_cfg)
 
    print(
        f"merged server: {json.dumps(merged.get('server', {}), sort_keys=True)}"
    )
    print(
        f"merged features: {json.dumps(merged.get('features', {}), sort_keys=True)}"
    )
    print(f"v1 unchanged: {v1 == v1_snapshot}")
 
 
if __name__ == "__main__":
    main()