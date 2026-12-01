import datetime
import re
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

MONTHS = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4,
    "May": 5, "Jun": 6, "Jul": 7, "Aug": 8,
    "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}
 
ISO_PATTERN = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
SLASH_PATTERN = re.compile(r"^(\d{2})/(\d{2})/(\d{4})$")
TEXT_PATTERN = re.compile(r"^(\d{1,2})\s([A-Z][a-z]{2})\s(\d{4})$")
 
 
def parse_date(text: str) -> datetime.date:

    if match := ISO_PATTERN.match(text):
        year, month, day = map(int, match.groups())

    elif match := SLASH_PATTERN.match(text):
        day, month, year = map(int, match.groups())

    elif match := TEXT_PATTERN.match(text):
        day_str, mon_str, year_str = match.groups()
        if mon_str not in MONTHS:
            raise ValueError("unrecognised format")
        day, month, year = int(day_str), MONTHS[mon_str], int(year_str)
    else:
        raise ValueError("unrecognised format")
 
    try:
        return datetime.date(year, month, day)
    except ValueError as exc:
        raise ValueError("invalid date") from exc
 
 
def main() -> None:
    counts = {
        "ok": 0,
        "invalid date": 0,
        "unrecognised format": 0,
    }
    data_path = BASE_DIR / "exercises/06-regex/data/dates.txt"
    with open(data_path, "r", encoding="utf-8") as file:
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
 
 
if __name__ == "__main__":
    main()
