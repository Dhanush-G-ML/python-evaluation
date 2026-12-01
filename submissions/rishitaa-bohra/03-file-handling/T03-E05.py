
import csv
from pathlib import Path


def filter_big_orders(src, dst, min_units=10):
    count = 0

    with open(src, "r", newline="", encoding="utf-8") as fin, \
         open(dst, "w", newline="", encoding="utf-8") as fout:

        reader = csv.DictReader(fin)

        fieldnames = reader.fieldnames + ["total"]
        writer = csv.DictWriter(fout, fieldnames=fieldnames)

        writer.writeheader()

        for row in reader:
            units = int(row["units"])

            if units >= min_units:
                total = units * float(row["unit_price"])
                row["total"] = f"{total:.2f}"

                writer.writerow(row)
                count += 1

    return count


# Main program
src = r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns\Python Training -Interns\03-file-handling\data\sales.csv"

dst = "output/big_orders.csv"

Path(dst).parent.mkdir(parents=True, exist_ok=True)

rows_kept = filter_big_orders(src, dst)

print("Rows kept:", rows_kept)

with open(dst, "r", newline="", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 6:
            break
        print(", ".join(next(csv.reader([line]))))
