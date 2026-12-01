import re
from collections import Counter

EMAIL_PATTERN = re.compile(r"[A-Za-z0-9_.+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")

def is_valid_email(text):
    return EMAIL_PATTERN.fullmatch(text) is not None

def extract_emails(text):
    return EMAIL_PATTERN.findall(text)

# --- File Processing ---
valid_count = 0
invalid_entries = []
domain_counts = Counter()

with open("data/contacts.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        name, email, _phone = [part.strip() for part in line.split("|")]
        
        if is_valid_email(email):
            valid_count += 1
            domain = email.split("@")[1].lower()
            domain_counts[domain] += 1
        else:
            invalid_entries.append((name, email))

# --- Output ---
print(f"Valid: {valid_count}")
print(f"Invalid: {len(invalid_entries)}")
for name, email in invalid_entries:
    print(f"  {name:<13}{email}")

print("Top domains:")
top_domains = sorted(domain_counts.items(), key=lambda item: (-item[1], item[0]))[:3]
for domain, count in top_domains:
    print(f"  {domain}: {count}")

sentence = "Write to ann@example.com or bob.smith@mail.example.org, not to carl@localhost."
print(f"In text: {extract_emails(sentence)}")
