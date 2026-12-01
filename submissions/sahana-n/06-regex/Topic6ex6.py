import re

IN_PATTERN = re.compile(
    r"(?:\+91[ -]?)?(?P<first>\d{5})[ -]?(?P<second>\d{5})"
)

US_PATTERN = re.compile(
    r"(?:\((?P<area_paren>\d{3})\)|(?P<area>\d{3}))[ -]?(?P<prefix>\d{3})-(?P<line>\d{4})"
)

def phone_kind(text):
    text = text.strip()
    if IN_PATTERN.fullmatch(text):
        return "IN"
    if US_PATTERN.fullmatch(text):
        return "US"
    return None

def normalize_phone(text):
    text = text.strip()
    if m := IN_PATTERN.fullmatch(text):
        return f"+91{m['first']}{m['second']}"
    if m := US_PATTERN.fullmatch(text):
        area = m["area_paren"] or m["area"]
        return f"+1{area}{m['prefix']}{m['line']}"
    return None

# --- File Processing ---
valid_samples = []
invalid_entries = []
counts = {"IN": 0, "US": 0, "invalid": 0}

with open("data/contacts.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        name, _email, phone = [part.strip() for part in line.split("|")]
        kind = phone_kind(phone)
        
        if kind:
            counts[kind] += 1
            if len(valid_samples) < 4:
                valid_samples.append((phone, kind, normalize_phone(phone)))
        else:
            counts["invalid"] += 1
            invalid_entries.append((name, phone))

# --- Output ---
for phone, kind, norm in valid_samples:
    print(f"{phone:<18}{kind}  {norm}")

print(f"India: {counts['IN']} | US: {counts['US']} | invalid: {counts['invalid']}")

for name, phone in invalid_entries:
    print(f"  {name:<13}{phone}")
