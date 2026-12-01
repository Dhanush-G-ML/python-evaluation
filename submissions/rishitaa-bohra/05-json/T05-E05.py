
import json
from pathlib import Path
from collections import Counter


def extract_users(response):
    if response.get("status") == "ok":
        return response["data"]

    message = response.get("message") or "unknown error"
    raise ValueError(f"API error: {message}")


def users_table(users):
    result = []

    for u in users:
        address = u.get("address") or {}

        city = address.get("city") or "unknown"

        email = u.get("email") or "unknown"

        if email != "unknown" and "@" in email:
            domain = email.split("@", 1)[1]
        else:
            domain = "unknown"

        result.append({
            "id": u.get("id"),
            "name": u.get("name"),
            "city": city,
            "domain": domain,
            "active": u.get("active")
        })

    return result


if __name__ == "__main__":

    # File locations
    DATA_DIR = Path(
        r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns\Python Training -Interns\05-json\data"
    )

    users_file = DATA_DIR / "users_api.json"
    error_file = DATA_DIR / "users_api_error.json"

    # Load successful API response
    with open(users_file, "r", encoding="utf-8") as f:
        response = json.load(f)

    users = extract_users(response)

    # Print API information
    print(
        f"status: {response['status']}, "
        f"page {response['page']}, "
        f"total {response['total']}"
    )

    # Convert users into flat dictionaries
    table = users_table(users)

    # Print first 8 users
    for user in table[:8]:
        print(
            f"{user['id']:>3} "
            f"{user['name']:<8} "
            f"{user['city']}"
        )

    # Count active users
    active_count = sum(1 for u in table if u["active"])

    print(f"Active: {active_count} of {len(table)}")

    # Count users without a city
    no_city = sum(1 for u in table if u["city"] == "unknown")

    print(f"Without a city: {no_city}")

    # Count email domains
    domains = Counter(u["domain"] for u in table)

    # Sort by frequency (descending), then alphabetically
    sorted_domains = sorted(
        domains.items(),
        key=lambda item: (-item[1], item[0])
    )

    for domain, count in sorted_domains:
        print(f"  {domain}: {count}")

    # Load error response
    with open(error_file, "r", encoding="utf-8") as f:
        error_response = json.load(f)

    try:
        extract_users(error_response)

    except ValueError as exc:
        print(f"Error response -> {exc}")
