import json
from pathlib import Path
from collections import Counter


def read_events(path):
    events = []
    bad_line_numbers = []

    with open(path, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            # Skip blank lines
            if not line:
                continue

            try:
                event = json.loads(line)
                events.append(event)

            except json.JSONDecodeError:
                bad_line_numbers.append(line_number)

    return events, bad_line_numbers


def write_jsonl(path, records):
    path = Path(path)

    path.parent.mkdir(parents=True, exist_ok=True)

    count = 0

    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record) + "\n")
            count += 1

    return count


def revenue_by_user(events):
    revenue = {}

    for event in events:
        if event.get("event") == "purchase":
            user = event["user"]
            amount = float(event["amount"])

            revenue[user] = revenue.get(user, 0) + amount

    for user in revenue:
        revenue[user] = round(revenue[user], 2)

    return revenue


def main():
    events, bad_lines = read_events("data/events.jsonl")

    print(f"Valid events: {len(events)}")
    print(f"Bad lines: {bad_lines}")

    # Event counts
    event_counts = Counter(
        event["event"]
        for event in events
    )

    for event_type in sorted(event_counts):
        count = event_counts[event_type]
        print(f"{event_type:<9}{count:>3}")

    # Revenue by user
    revenue = revenue_by_user(events)

    for user, amount in sorted(
        revenue.items(),
        key=lambda item: (-item[1], item[0])
    ):
        print(f"{user:<6}{amount:>8.2f}")

    # Purchase events only
    purchases = [
        event
        for event in events
        if event["event"] == "purchase"
    ]

    output_file = "output/purchases.jsonl"

    written = write_jsonl(output_file, purchases)

    print(f"Purchases written: {written}")

    read_back, bad_back = read_events(output_file)

    print(
        f"Read back: {len(read_back)} "
        f"bad: {bad_back} "
        f"equal: {read_back == purchases}"
    )


if __name__ == "__main__":
    main()