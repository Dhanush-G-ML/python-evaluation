# T05-E08 - JSON Lines event log
#
# `data/events.jsonl` has one JSON object per line (an event log), but a few lines are damaged. Write:
#
# - `read_events(path)` - returns `(events, bad_line_numbers)`; skips blank lines silently and records the 1-based number of every line that is not valid JSON (catch `json.JSONDecodeError`).
# - `write_jsonl(path, records)` - one `json.dumps` per line; creates the parent folder; returns the number of records.
# - `revenue_by_user(events)` - sum of `amount` of the `purchase` events per user, rounded to 2 decimals.
#
# Print: `Valid events: <n>`, `Bad lines: <list>`, the count of each event type sorted by name (name left-aligned width 9, count right-aligned width 3), revenue per user from highest to lowest (user left-aligned width 6, amount right-aligned width 8 with 2 decimals), then write only the purchase events to `output/purchases.jsonl` and print `Purchases written: <n>`, and read the file back: `Read back: <n> bad: <list> equal: <True/False>`.

import json
from collections import Counter, defaultdict
from pathlib import Path


def read_events(path):
    events = []
    bad_line_numbers = []

    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                bad_line_numbers.append(line_no)

    return events, bad_line_numbers


def write_jsonl(path, records):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record) + "\n")

    return len(records)


def revenue_by_user(events):
    revenue = defaultdict(float)

    for event in events:
        if event.get("type") == "purchase":
            user = event.get("user")
            amount = float(event.get("amount", 0))
            revenue[user] += amount

    return {user: round(total, 2) for user, total in revenue.items()}


def main():
    events, bad_lines = read_events("data/events.jsonl")

    print(f"Valid events: {len(events)}")
    print(f"Bad lines: {bad_lines}")

    type_counts = Counter(event.get("type") for event in events)

    for event_type in sorted(type_counts):
        print(f"{event_type}{type_counts[event_type]}")

    revenue = revenue_by_user(events)

    for user, amount in sorted(
        revenue.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(f"{user:<6}{amount:>8.2f}")

    purchases = [e for e in events if e.get("type") == "purchase"]

    written = write_jsonl("output/purchases.jsonl", purchases)
    print(f"Purchases written: {written}")

    read_back, bad_back = read_events("output/purchases.jsonl")

    print(
        f"Read back: {len(read_back)} "
        f"bad: {bad_back} "
        f"equal: {read_back == purchases}"
    )


if __name__ == "__main__":
    main()