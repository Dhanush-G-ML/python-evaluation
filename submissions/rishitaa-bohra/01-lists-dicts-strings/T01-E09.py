import csv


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
    with open("C:/Users/Rishitaa.Bohra/Downloads/Python Training -Interns/Python Training -Interns/01-lists-dicts-strings/data/employees.csv", newline="") as f:
        employees = list(csv.DictReader(f))

    with open("C:/Users/Rishitaa.Bohra/Downloads/Python Training -Interns/Python Training -Interns/01-lists-dicts-strings/data/words.txt") as f:
        words = f.read().split()

    stock = {
        "apples": 12,
        "pears": 5,
        "plums": 12,
        "figs": 30,
        "dates": 5,
    }

    # First 8 employees
    for emp in sort_employees(employees)[:8]:
        print(
            f"{emp['department']:<12}"
            f"{emp['name']:<14}"
            f"{int(emp['salary']):>7}"
        )

    # First 8 words
    print(sort_words(words)[:8])

    # Stock sorted by value
    print(sort_by_value(stock))


if __name__ == "__main__":
    main()