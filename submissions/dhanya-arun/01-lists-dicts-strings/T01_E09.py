# T01-E09 - Sorting with key functions
#
# Write three functions:
#
# 1. `sort_employees(rows)` - sort employee dictionaries by department (A to Z), then salary (highest first), then name (A to Z).
# 2. `sort_words(words)` - sort by length, then alphabetically.
# 3. `sort_by_value(d)` - list of `(key, value)` pairs sorted by value descending, ties by key ascending.
#
# Using `data/employees.csv` and `data/words.txt`, print the first 8 sorted employees as `department` (width 12), `name` (width 14), `salary` (right-aligned, width 7); then the first 8 sorted words as a list; then `sort_by_value(stock)`.

import csv
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]
 

def sort_employees(rows):
    return sorted(
        rows,
        key=lambda r: (
            r["department"],
            -int(r["salary"]),
            r["name"]
        )
    )


def sort_words(words):
    return sorted(words, key=lambda w: (len(w), w))


def sort_by_value(d):
    return sorted(
        d.items(),
        key=lambda item: (-item[1], item[0])
    )


def main():
    with open(BASE_DIR / "exercises/01-lists-dicts-strings/data/employees.csv", newline="") as f:
        employees = list(csv.DictReader(f))

    with open(BASE_DIR / "exercises/01-lists-dicts-strings/data/words.txt") as f:
        words = f.read().split()

    stock = {
        "apples": 12,
        "pears": 5,
        "plums": 12,
        "figs": 30,
        "dates": 5,
    }

    for emp in sort_employees(employees)[:8]:
        print(
            f"{emp['department']:<12}"
            f"{emp['name']:<14}"
            f"{int(emp['salary']):>7}"
        )

    print(sort_words(words)[:8])

    print(sort_by_value(stock))


if __name__ == "__main__":
    main()