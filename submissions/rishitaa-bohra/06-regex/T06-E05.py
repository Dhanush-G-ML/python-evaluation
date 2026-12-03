import re
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

EMAIL_PATTERN = re.compile(
    r'[A-Za-z0-9_.+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}'
)

EXTRACT_PATTERN = re.compile(
    r'(?<![A-Za-z0-9_.+@-])'
    r'[A-Za-z0-9_.+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}'
    r'(?![A-Za-z0-9.@-])'
)


def is_valid_email(text):
    return EMAIL_PATTERN.fullmatch(text) is not None


def extract_emails(text):
    return EXTRACT_PATTERN.findall(text)


def main():
    file_path = BASE_DIR /"exercises/06-regex/data/contacts.txt"

    valid = []
    invalid = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) != 3:
                continue

            name, email, phone = [part.strip() for part in parts]

            if is_valid_email(email):
                valid.append((name, email))
            else:
                invalid.append((name, email))

    print(f"Valid: {len(valid)}")
    print(f"Invalid: {len(invalid)}")

    for name, email in invalid:
        print(f"  {name:<13} {email}")

    domains = Counter(
        email.split("@")[1].lower()
        for name, email in valid
    )

    print("Top domains:")

    for domain, count in sorted(
        domains.items(),
        key=lambda item: (-item[1], item[0])
    )[:3]:
        print(f"  {domain}: {count}")

    sentence = "Write to ann@example.com or bob.smith@mail.example.org, not to carl@localhost."

    print("In text:", extract_emails(sentence))


if __name__ == "__main__":
    main()
