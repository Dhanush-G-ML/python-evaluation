import re
from collections import Counter
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

ENTRY_PATTERN = re.compile(
    r'(?P<date>\d{4}-\d{2}-\d{2}) '
    r'(?P<time>\d{2}:\d{2}:\d{2}),\d{3} '
    r'(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL) '
    r'\[(?P<module>[^\]]+)\] '
    r'(?P<message>.*)'
)

REQUEST_PATTERN = re.compile(r'completed in (\d+)ms')
TIMEOUT_PATTERN = re.compile(r'after (\d+)s')
HOST_PATTERN = re.compile(r'host=(\d{1,3}(?:\.\d{1,3}){3})')
EXCEPTION_PATTERN = re.compile(
    r'^(\w+(?:Error|Exception))',
    re.MULTILINE
)


def analyze_app_log(text):
    entries = []
    continuation_lines = 0
    current_entry = None
    continuations = []

    for line in text.splitlines():
        if not line.strip():
            continue

        match = ENTRY_PATTERN.fullmatch(line)

        if match:
            if current_entry is not None:
                entries.append((current_entry, continuations))

            current_entry = match.groupdict()
            continuations = []

        else:
            continuation_lines += 1
            continuations.append(line)

    if current_entry is not None:
        entries.append((current_entry, continuations))

    by_level = Counter(
        entry["level"] for entry, _ in entries
    )

    by_level = dict(sorted(by_level.items()))

    problems = []
    request_times = []
    timeout_seconds = 0
    hosts = set()
    exceptions = []

    for entry, continuation in entries:
        message = entry["message"]

        if entry["level"] in ("ERROR", "CRITICAL"):
            problems.append((
                entry["time"],
                entry["module"],
                message
            ))

        request_times.extend(
            int(n) for n in REQUEST_PATTERN.findall(message)
        )

        timeout_seconds += sum(
            int(n) for n in TIMEOUT_PATTERN.findall(message)
        )

        hosts.update(HOST_PATTERN.findall(message))

        traceback = "\n".join(continuation)
        exceptions.extend(EXCEPTION_PATTERN.findall(traceback))

    avg_request_ms = (
        round(sum(request_times) / len(request_times), 1)
        if request_times else None
    )

    return {
        "entries": len(entries),
        "continuation_lines": continuation_lines,
        "by_level": by_level,
        "problems": problems,
        "avg_request_ms": avg_request_ms,
        "timeout_seconds": timeout_seconds,
        "hosts": sorted(hosts),
        "exceptions": exceptions
    }


def main():
    file_path = BASE_DIR / "exercises/06-regex/data/app.log"

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    result = analyze_app_log(text)

    print(
        f"Entries: {result['entries']} | "
        f"continuation lines: {result['continuation_lines']}"
    )

    print(f"By level: {result['by_level']}")

    print("Errors and criticals:")
    for time, module, message in result["problems"]:
        print(f"  {time} {module:<13}{message}")

    if result["avg_request_ms"] is None:
        print("Average request time: None")
    else:
        print(f"Average request time: {result['avg_request_ms']} ms")

    print(f"Total timeout seconds: {result['timeout_seconds']}")

    print(f"Hosts: {', '.join(result['hosts'])}")

    print(f"Exception types: {result['exceptions']}")


if __name__ == "__main__":
    main()
