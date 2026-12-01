import re
from collections import Counter
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

LOG_PATTERN = re.compile(
    r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) '
    r'- - '
    r'\[(?P<time>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) '
    r'(?P<path>\S+) '
    r'HTTP/\d\.\d" '
    r'(?P<status>\d{3}) '
    r'(?P<size>\d+|-)'
)


def parse_line(line):
    match = LOG_PATTERN.fullmatch(line.strip())

    if not match:
        return None

    data = match.groupdict()
    data["status"] = int(data["status"])
    data["size"] = 0 if data["size"] == "-" else int(data["size"])

    return data


def main():
    file_path = BASE_DIR /"exercises/06-regex/data/access.log"

    parsed = []
    unparsed_lines = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            entry = parse_line(line)

            if entry is None:
                unparsed_lines.append(line_number)
            else:
                parsed.append(entry)

    print(f"Parsed: {len(parsed)}")
    print(f"Unparsed lines: {unparsed_lines}")
    print(f"First entry: {parsed[0]}")

    status_counts = Counter(entry["status"] for entry in parsed)

    print("Status codes:")
    for status in sorted(status_counts):
        print(f"  {status}: {status_counts[status]}")

    ip_counts = Counter(entry["ip"] for entry in parsed)

    print("Top IPs:")
    for ip, count in sorted(
        ip_counts.items(),
        key=lambda item: (-item[1], item[0])
    )[:3]:
        print(f"  {ip}: {count}")

    total_bytes = sum(entry["size"] for entry in parsed)

    print(f"Total bytes: {total_bytes}")


if __name__ == "__main__":
    main()
