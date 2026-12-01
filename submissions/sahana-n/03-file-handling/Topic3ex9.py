import csv
from pathlib import Path


def clean_name(text):
    return " ".join(text.split()).title()


def clean_city(text):
    return " ".join(text.split()).title()


def clean_phone(phone):
    phone = phone.strip()

    if phone.startswith("+"):
        digits = "".join(ch for ch in phone[1:] if ch.isdigit())
        return "+" + digits

    return "".join(ch for ch in phone if ch.isdigit())


def valid_email(email):
    if " " in email:
        return False

    if email.count("@") != 1:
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
    read_count = 0
    kept_count = 0

    rejected = {
        "missing name": 0,
        "invalid email": 0,
        "duplicate email": 0,
    }

    seen_emails = set()

    with open(src, newline="", encoding="utf-8") as fin, \
         open(good_dst, "w", newline="", encoding="utf-8") as good_out, \
         open(reject_dst, "w", newline="", encoding="utf-8") as reject_out:

        reader = csv.DictReader(fin)

        good_writer = csv.DictWriter(
            good_out,
            fieldnames=["name", "email", "phone", "city"]
        )
        good_writer.writeheader()

        reject_writer = csv.DictWriter(
            reject_out,
            fieldnames=["row", "reason", "name", "email"]
        )
        reject_writer.writeheader()

        for row_num, row in enumerate(reader, start=1):
            read_count += 1

            raw_name = row["name"].strip()
            raw_email = row["email"].strip()

            name = clean_name(raw_name)
            email = raw_email.lower()

            # 1. Missing name
            if not name:
                reason = "missing name"

                reject_writer.writerow({
                    "row": row_num,
                    "reason": reason,
                    "name": raw_name,
                    "email": raw_email,
                })

                rejected[reason] += 1
                continue

            # 2. Invalid email
            if not valid_email(email):
                reason = "invalid email"

                reject_writer.writerow({
                    "row": row_num,
                    "reason": reason,
                    "name": raw_name,
                    "email": raw_email,
                })

                rejected[reason] += 1
                continue

            # 3. Duplicate email
            if email in seen_emails:
                reason = "duplicate email"

                reject_writer.writerow({
                    "row": row_num,
                    "reason": reason,
                    "name": raw_name,
                    "email": raw_email,
                })

                rejected[reason] += 1
                continue

            seen_emails.add(email)

            phone = clean_phone(row["phone"])
            city = clean_city(row["city"])

            good_writer.writerow({
                "name": name,
                "email": email,
                "phone": phone,
                "city": city,
            })

            kept_count += 1

    return {
        "read": read_count,
        "kept": kept_count,
        "rejected": rejected,
    }


def main():
    src = "data/dirty_contacts.csv"

    Path("output").mkdir(exist_ok=True)

    good_dst = "output/clean_contacts.csv"
    reject_dst = "output/rejects.csv"

    summary = clean_contacts(
        src,
        good_dst,
        reject_dst,
    )

    print(f"Rows read: {summary['read']}")
    print(f"Rows kept: {summary['kept']}")

    for reason in sorted(summary["rejected"]):
        print(
            f"Rejected ({reason}): "
            f"{summary['rejected'][reason]}"
        )

    print("--- rejects.csv ---")

    with open(reject_dst, newline="", encoding="utf-8") as f:
        for line in f:
            print(line.rstrip())

    print("--- first 4 lines of clean_contacts.csv ---")

    with open(good_dst, newline="", encoding="utf-8") as f:
        for i, line in enumerate(f):
            print(line.rstrip())

            if i == 3:  # header + first 3 rows
                break


if __name__ == "__main__":
    main()