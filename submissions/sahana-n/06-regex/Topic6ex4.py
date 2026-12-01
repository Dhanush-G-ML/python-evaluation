import re
from datetime import date

ISO_PATTERN = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
SLASH_PATTERN = re.compile(r"(\d{2})/(\d{2})/(\d{4})")
TEXT_PATTERN = re.compile(r"(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})")

MONTHS = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4,
    "May": 5, "Jun": 6, "Jul": 7, "Aug": 8,
    "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}

def parse_date(text):
    text = text.strip()
    
    if m := ISO_PATTERN.fullmatch(text):
        year, month, day = map(int, m.groups())
    elif m := SLASH_PATTERN.fullmatch(text):
        day, month, year = map(int, m.groups())
    elif m := TEXT_PATTERN.fullmatch(text):
        day_str, month_str, year_str = m.groups()
        day, month, year = int(day_str), MONTHS[month_str], int(year_str)
    else:
        raise ValueError("unrecognised format")

    try:
        return date(year, month, day)
    except ValueError:
        raise ValueError("invalid date")

# --- File Processing & Summary ---
counts = {"ok": 0, "invalid date": 0, "unrecognised format": 0}

with open("data/dates.txt", "r", encoding="utf-8") as file:
    for line in file:
        raw_text = line.rstrip("\r\n")
        try:
            parsed = parse_date(raw_text)
            result = parsed.isoformat()
            counts["ok"] += 1
        except ValueError as err:
            result = str(err)
            counts[result] += 1
            
        print(f"{raw_text:<15} -> {result}")

print(counts)
