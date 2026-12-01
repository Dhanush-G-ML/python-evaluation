import json
from collections import Counter


def extract_users(response):
    if response.get("status") == "ok":
        return response["data"]

    message = response.get("message", "unknown error")
    raise ValueError(f"API error: {message}")


def users_table(users):
    result = []

    for user in users:
        address = user.get("address") or {}

        city = address.get("city") or "unknown"

        email = user.get("email")

        if email and "@" in email:
            domain = email.split("@", 1)[1]
        else:
            domain = "unknown"

        result.append({
            "id": user["id"],
            "name": user["name"],
            "city": city,
            "domain": domain,
            "active": user["active"],
        })

    return result


def main():
    with open("data/users_api.json", encoding="utf-8") as f:
        response = json.load(f)

    users = extract_users(response)
    table = users_table(users)

    print(
        f"status: {response['status']}, "
        f"page {response['page']}, "
        f"total {response['total']}"
    )

    for user in table[:8]:
        print(
            f"{user['id']:>3} "
            f"{user['name']:<8} "
            f"{user['city']}"
        )

    active_count = sum(
        user["active"]
        for user in table
    )

    print(
        f"Active: {active_count} of {len(table)}"
    )

    no_city = sum(
        user["city"] == "unknown"
        for user in table
    )

    print(
        f"Without a city: {no_city}"
    )

    domains = Counter(
        user["domain"]
        for user in table
    )

    for domain, count in sorted(
        domains.items(),
        key=lambda item: (-item[1], item[0])
    ):
        print(f" {domain}: {count}")

    with open(
        "data/users_api_error.json",
        encoding="utf-8"
    ) as f:
        error_response = json.load(f)

    try:
        extract_users(error_response)

    except ValueError as exc:
        print(f"Error response -> {exc}")


if __name__ == "__main__":
    main()