import re
from collections import Counter

LOG_PATTERN = re.compile(
    r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) - - '
    r'\[(?P<time>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) HTTP/\d+(?:\.\d+)?" '
    r'(?P<status>\d{3}) (?P<size>\d+|-)'
)

def parse_line(line):
    m = LOG_PATTERN.fullmatch(line.strip())
    if not m:
        return None
    
    data = m.groupdict()
    data["status"] = int(data["status"])
    data["size"] = 0 if data["size"] == "-" else int(data["size"])
    return data

# --- File Processing ---
parsed_entries = []
unparsed_lines = []
status_counts = Counter()
ip_counts = Counter()
total_bytes = 0

with open("data/access.log", "r", encoding="utf-8") as file:
    for line_num, line in enumerate(file, start=1):
        entry = parse_line(line)
        if entry is None:
            unparsed_lines.append(line_num)
        else:
            parsed_entries.append(entry)
            status_counts[entry["status"]] += 1
            ip_counts[entry["ip"]] += 1
            total_bytes += entry["size"]

# --- Output ---
print(f"Parsed: {len(parsed_entries)}")
print(f"Unparsed lines: {unparsed_lines}")
print(f"First entry: {parsed_entries[0]}")

print("Status codes:")
for status in sorted(status_counts):
    print(f"  {status}: {status_counts[status]}")

print("Top IPs:")
top_ips = sorted(ip_counts.items(), key=lambda item: (-item[1], item[0]))[:3]
for ip, count in top_ips:
    print(f"  {ip}: {count}")

print(f"Total bytes: {total_bytes}")
