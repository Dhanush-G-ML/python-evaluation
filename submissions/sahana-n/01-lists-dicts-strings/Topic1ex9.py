import csv
from pathlib import Path


def sort_employees(rows):
    return sorted(
        rows,
        key=lambda row: (row["department"], -int(row["salary"]), row["name"]),
    )


def sort_words(words):
    return sorted(words, key=lambda word: (len(word), word))


def sort_by_value(d):
    return sorted(d.items(), key=lambda item: (-item[1], item[0]))


def main():
    data_dir = Path(__file__).parent / "data"

    with (data_dir / "employees.csv").open(newline="", encoding="utf-8") as employees_file:
        employees = list(csv.DictReader(employees_file))

    with (data_dir / "words.txt").open(encoding="utf-8") as words_file:
        words = [word.strip() for word in words_file]

    for employee in sort_employees(employees)[:8]:
        print(
            f"{employee['department']:<12}"
            f"{employee['name']:<14}"
            f"{int(employee['salary']):>7}"
        )

    print(sort_words(words)[:8])

    stock = {"apples": 12, "pears": 5, "plums": 12, "figs": 30, "dates": 5}
    print(sort_by_value(stock))


if __name__ == "__main__":
    main()
