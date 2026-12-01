import json
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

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
    data_path = BASE_DIR / "exercises/05-json/data/events.jsonl"
    events, bad_lines = read_events(data_path)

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
