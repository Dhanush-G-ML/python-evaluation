# T01-E07 - Department salary summary
#
# Read `data/employees.csv` (columns `id,name,department,city,salary`). Write `summarize(rows)` that returns, for each department, a dictionary with `count`, `average` (rounded to 2 decimals) and `top` (name of the best paid person). Print a table with departments in alphabetical order. Columns: department left-aligned (width 12), count right-aligned (width 6), average right-aligned (width 12, two decimals), then two spaces and the top earner.

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

def summarize(rows):
    departments = {}

    for row in rows:
        department = row["department"]
        salary = int(row["salary"])

        if department not in departments:
            departments[department] = {
                "count": 0,
                "total": 0,
                "top": row["name"],
                "top_salary": salary,
            }

        summary = departments[department]
        summary["count"] += 1
        summary["total"] += salary

        if salary > summary["top_salary"]:
            summary["top"] = row["name"]
            summary["top_salary"] = salary

    return {
        department: {
            "count": summary["count"],
            "average": round(summary["total"] / summary["count"], 2),
            "top": summary["top"],
        }
        for department, summary in departments.items()
    }


def main():
    with open(BASE_DIR / "exercises/01-lists-dicts-strings/data/employees.csv", newline="") as f:
        rows = list(csv.DictReader(f))

    summary = summarize(rows)

    print(
        f"{'Department':<12}"
        f"{'Count':>6}"
        f"{'Average':>12}  "
        f"Top earner"
    )

    for dept in sorted(summary):
        data = summary[dept]
        print(
            f"{dept:<12}"
            f"{data['count']:>6}"
            f"{data['average']:>12.2f}  "
            f"{data['top']}"
        )


if __name__ == "__main__":
    main()