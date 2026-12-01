import csv
from pathlib import Path


def filter_big_orders(src, dst, min_units=10):
    rows_written = 0

    with open(src, newline="") as fin, open(dst, "w", newline="") as fout:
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
                rows_written += 1

    return rows_written


def main():
    src = "data/sales.csv"
    dst = "output/big_orders.csv"

    Path("output").mkdir(exist_ok=True)

    count = filter_big_orders(src, dst)

    print(f"Rows kept: {count}")

    with open(dst, newline="") as f:
        for i, line in enumerate(f):
            print(line.strip())
            if i == 5:  # header + first 5 rows
                break


if __name__ == "__main__":
    main()