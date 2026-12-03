import re
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

INDIA_PATTERN = re.compile(
    r"^(?:\+91[ -]?)?(?P<part1>\d{5})[ -]?(?P<part2>\d{5})$")
 
US_PATTERN = re.compile(
    r"^(?:\((?P<area_paren>\d{3})\)|(?P<area_plain>\d{3}))[ -]?(?P<prefix>\d{3})-(?P<line>\d{4})$")
 
 
def phone_kind(text: str) -> str | None:
    text = text.strip()
    if INDIA_PATTERN.fullmatch(text):
        return "IN"
    if US_PATTERN.fullmatch(text):
        return "US"
    return None
 
 
def normalize_phone(text: str) -> str | None:
    text = text.strip()
 
    in_match = INDIA_PATTERN.fullmatch(text)
    if in_match:
        return f"+91{in_match.group('part1')}{in_match.group('part2')}"
 
    us_match = US_PATTERN.fullmatch(text)
    if us_match:
        area = us_match.group("area_paren") or us_match.group("area_plain")
        return f"+1{area}{us_match.group('prefix')}{us_match.group('line')}"
 
    return None
 
 
def process_contacts(filepath: str = str(BASE_DIR/ "exercises/06-regex/data/contacts.txt")) -> None:
    valid_records = []
    invalid_records = []
    counts = {"IN": 0, "US": 0, "invalid": 0}
 
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
 
            parts = [part.strip() for part in line.split("|")]
            if len(parts) < 3:
                continue
 
            name, _email, phone = parts[0], parts[1], parts[2]
            kind = phone_kind(phone)
 
            if kind in ("IN", "US"):
                counts[kind] += 1
                valid_records.append((phone, kind, normalize_phone(phone)))
            else:
                counts["invalid"] += 1
                invalid_records.append((name, phone))
 
    for phone, kind, normalized in valid_records[:4]:
        print(f"{phone:<18}{kind}  {normalized}")
 
    print(
        f"India: {counts['IN']} | US: {counts['US']} | invalid: {counts['invalid']}"
    )
 
    for name, phone in invalid_records:
        print(f"{name:<13}{phone}")
 
 
if __name__ == "__main__":
    process_contacts()
