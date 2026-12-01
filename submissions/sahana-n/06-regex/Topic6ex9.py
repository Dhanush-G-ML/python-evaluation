import re
from collections import Counter

ENTRY_PATTERN = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2}),\d{3}\s+"
    r"(?P<level>[A-Z]+)\s+"
    r"\[(?P<module>[^\]]+)\]\s+"
    r"(?P<message>.*)$"
)

REQUEST_MS_PATTERN = re.compile(r"completed in (\d+)ms")
TIMEOUT_S_PATTERN = re.compile(r"after (\d+)s")
HOST_PATTERN = re.compile(r"host=(\d{1,3}(?:\.\d{1,3}){3})")
EXCEPTION_PATTERN = re.compile(r"^(\w+(?:Error|Exception))", flags=re.MULTILINE)


def analyze_app_log(text):
    entries_count = 0
    continuation_count = 0
    level_counts = Counter()
    problems = []
    request_times = []
    timeout_seconds = 0
    hosts = set()
    continuation_lines = []

    for raw_line in text.splitlines():
        if not raw_line.strip():
            continue

        match = ENTRY_PATTERN.fullmatch(raw_line)
        if match:
            entries_count += 1
            data = match.groupdict()
            level = data["level"]
            message = data["message"]

            level_counts[level] += 1

            if level in ("ERROR", "CRITICAL"):
                problems.append((data["time"], data["module"], message))

            for ms in REQUEST_MS_PATTERN.findall(message):
                request_times.append(int(ms))

            for sec in TIMEOUT_S_PATTERN.findall(message):
                timeout_seconds += int(sec)

            for ip in HOST_PATTERN.findall(message):
                hosts.add(ip)
        else:
            continuation_count += 1
            continuation_lines.append(raw_line)

    avg_request_ms = (
        round(sum(request_times) / len(request_times), 1)
        if request_times
        else None
    )

    continuation_text = "\n".join(continuation_lines)
    exceptions = EXCEPTION_PATTERN.findall(continuation_text)

    return {
        "entries": entries_count,
        "continuation_lines": continuation_count,
        "by_level": dict(sorted(level_counts.items())),
        "problems": problems,
        "avg_request_ms": avg_request_ms,
        "timeout_seconds": timeout_seconds,
        "hosts": sorted(hosts),
        "exceptions": exceptions,
    }


# --- File Processing & Report ---
with open("data/app.log", "r", encoding="utf-8") as file:
    report = analyze_app_log(file.read())

print(f"Entries: {report['entries']} | continuation lines: {report['continuation_lines']}")
print(f"By level: {report['by_level']}")

print("Errors and criticals:")
for time_str, module, message in report["problems"]:
    print(f"  {time_str} {module:<12} {message}")

avg_display = f"{report['avg_request_ms']} ms" if report["avg_request_ms"] is not None else "None"
print(f"Average request time: {avg_display}")
print(f"Total timeout seconds: {report['timeout_seconds']}")
print(f"Hosts: {', '.join(report['hosts'])}")
print(f"Exception types: {report['exceptions']}")
