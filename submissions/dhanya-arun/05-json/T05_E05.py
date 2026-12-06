# T05-E05 - Read an API-style response
#
# `data/users_api.json` imitates the response of a web API: `status`, paging fields and a `data` list of users. Some users have no `address` key, some have `address.city` set to `null`, `last_login` can be `null`, and one user has a `null` email. `data/users_api_error.json` imitates an error response.
#
# Write `extract_users(response)` that returns `response["data"]` when `status` is `"ok"` and otherwise raises `ValueError("API error: <message>")` (use `unknown error` when there is no message). Write `users_table(users)` returning one flat dictionary per user with `id`, `name`, `city` (`"unknown"` when the address or city is missing or null), `domain` (the part of the email after `@`, or `"unknown"` when the email is missing or `null`) and `active`.
#
# Print: `status: <status>, page <page>, total <total>`; the first 8 users as `id` (width 3, right-aligned), a space, `name` (left-aligned width 8), a space, `city`; `Active: <n> of <total>`; `Without a city: <n>`; the e-mail domains with counts (most common first, ties alphabetical) as `  <domain>: <n>`; and finally what happens with the error response (`Error response -> <message>`).


import json
from pathlib import Path
from collections import Counter
 
BASE_DIR = Path(__file__).resolve().parents[3]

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

    DATA_DIR = BASE_DIR/"exercises/05-json/data"

    users_file = DATA_DIR / "users_api.json"
    error_file = DATA_DIR / "users_api_error.json"

    with open(users_file, "r", encoding="utf-8") as f:
        response = json.load(f)

    users = extract_users(response)

    print(
        f"status: {response['status']}, "
        f"page {response['page']}, "
        f"total {response['total']}"
    )

    table = users_table(users)

    for user in table[:8]:
        print(
            f"{user['id']:>3} "
            f"{user['name']:<8} "
            f"{user['city']}"
        )

    active_count = sum(1 for u in table if u["active"])

    print(f"Active: {active_count} of {len(table)}")

    no_city = sum(1 for u in table if u["city"] == "unknown")

    print(f"Without a city: {no_city}")

    domains = Counter(u["domain"] for u in table)

    sorted_domains = sorted(
        domains.items(),
        key=lambda item: (-item[1], item[0])
    )

    for domain, count in sorted_domains:
        print(f"  {domain}: {count}")

    with open(error_file, "r", encoding="utf-8") as f:
        error_response = json.load(f)

    try:
        extract_users(error_response)

    except ValueError as exc:
        print(f"Error response -> {exc}")
