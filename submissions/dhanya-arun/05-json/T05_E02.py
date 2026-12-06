# T05-E02 - Read a config file
#
# Load `data/config.json` with `json.load`. Write `get_nested(data, path, default=None)` that follows a dotted path such as `"server.timeouts.read"` and returns the value, or `default` when any step of the path is missing (also when a step is not a dictionary). A value of `False` or `0` is a real value and must be returned, not the default. Print each path in the list below as `<path> = <repr of value>`, using the default shown, then print the admins joined with `, ` and their count.

import json
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

def get_nested(data, path, default=None):
    current = data

    for key in path.split("."):
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]

    return current

data_path= BASE_DIR / "exercises/05-json/data/config.json"

with open(data_path, "r") as f:
    data = json.load(f)

paths = [
    ("app.name", None),
    ("server.port", None),
    ("server.timeouts.read", None),
    ("database.pool.max", None),
    ("features.beta_dashboard", None),
    ("cache.ttl", 60),
    ("server.host.name", "n/a"),
]

for path, default in paths:
    value = get_nested(data, path, default)
    print(f"{path} = {value!r}")

admins = get_nested(data, "admins", [])
print(f"admins: {', '.join(admins)} ({len(admins)})")