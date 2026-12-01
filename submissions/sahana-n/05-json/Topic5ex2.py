import json
from pathlib import Path
 
 
def get_nested(data, path, default=None):
    current = data
    for key in path.split("."):
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current
 
 
def main():
    config_path = Path("data/config.json")
    with open(config_path, encoding="utf-8-sig") as f:
        config = json.load(f)
 
    queries = [
        ("app.name", None),
        ("server.port", None),
        ("server.timeouts.read", None),
        ("database.pool.max", None),
        ("features.beta_dashboard", None),
        ("cache.ttl", 60),
        ("server.host.name", "n/a"),
    ]
 
    for path, default in queries:
        value = get_nested(config, path, default)
        print(f"{path} = {value!r}")
 
    admins = get_nested(config, "admins", [])
    if not isinstance(admins, list):
        admins = []
    print(f"admins: {', '.join(admins)} ({len(admins)})")
 
 
if __name__ == "__main__":
    main()