
import csv
from pathlib import Path


def clean_name(name):
    return " ".join(name.split()).title()


def clean_phone(phone):
    phone = phone.strip()
    digits = "".join(ch for ch in phone if ch.isdigit())

    if phone.startswith("+"):
        return "+" + digits

    return digits


def valid_email(email):
    if email.count("@") != 1:
        return False

    if " " in email:
        return False

    local, domain = email.split("@")

    if not local:
        return False

    if "." not in domain:
        return False

    if domain.startswith(".") or domain.endswith("."):
        return False

    return True


def clean_contacts(src, good_dst, reject_dst):
    read = 0
    kept = 0
    rejected = {}
    seen = set()

    with open(src, "r", newline="", encoding="utf-8") as fin, \
         open(good_dst, "w", newline="", encoding="utf-8") as good_file, \
         open(reject_dst, "w", newline="", encoding="utf-8") as reject_file:

        reader = csv.DictReader(fin)

        good_fields = ["name", "email", "phone", "city"]
        reject_fields = ["row", "reason", "name", "email"]

        good_writer = csv.DictWriter(good_file, fieldnames=good_fields)
        reject_writer = csv.DictWriter(reject_file, fieldnames=reject_fields)

        good_writer.writeheader()
        reject_writer.writeheader()

        for row_number, row in enumerate(reader, start=1):
            read += 1

            original_name = row["name"].strip()
            original_email = row["email"].strip()

            name = clean_name(original_name)
            email = original_email.lower().strip()

            reason = None

            if not name:
                reason = "missing name"

            elif not valid_email(email):
                reason = "invalid email"

            elif email in seen:
                reason = "duplicate email"

            if reason:
                rejected[reason] = rejected.get(reason, 0) + 1

                reject_writer.writerow({
                    "row": row_number,
                    "reason": reason,
                    "name": original_name,
                    "email": original_email
                })

            else:
                seen.add(email)

                good_writer.writerow({
                    "name": name,
                    "email": email,
                    "phone": clean_phone(row["phone"]),
                    "city": " ".join(row["city"].split()).title()
                })

                kept += 1

    return {
        "read": read,
        "kept": kept,
        "rejected": rejected
    }


# Main program
src = r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns\Python Training -Interns\03-file-handling\data\dirty_contacts.csv"

good_dst = "output/clean_contacts.csv"
reject_dst = "output/rejects.csv"

Path("output").mkdir(parents=True, exist_ok=True)

summary = clean_contacts(src, good_dst, reject_dst)

print("Rows read:", summary["read"])
print("Rows kept:", summary["kept"])

for reason in ["duplicate email", "invalid email", "missing name"]:
    if reason in summary["rejected"]:
        print(f"Rejected ({reason}): {summary['rejected'][reason]}")

print("--- rejects.csv ---")

with open(reject_dst, "r", newline="", encoding="utf-8") as f:
    print(f.read(), end="")

print("--- first 4 lines of clean_contacts.csv ---")

with open(good_dst, "r", newline="", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 4:
            break
        print(line, end="")
