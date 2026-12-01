import csv
from pathlib import Path


def summarize(rows):
    departments = {}

    for row in rows:
        dept = row["department"]
        salary = int(row["salary"])  # convert salary to int

        if dept not in departments:
            departments[dept] = {
                "count": 0,
                "total": 0,
                "top": "",
                "top_salary": 0,
            }

        departments[dept]["count"] += 1
        departments[dept]["total"] += salary

        if salary > departments[dept]["top_salary"]:
            departments[dept]["top_salary"] = salary
            departments[dept]["top"] = row["name"]

    result = {}

    for dept, data in departments.items():
        result[dept] = {
            "count": data["count"],
            "average": round(data["total"] / data["count"], 2),
            "top": data["top"],
        }

    return result


def main():
    with open("C:/Users/Rishitaa.Bohra/Downloads/Python Training -Interns/Python Training -Interns/01-lists-dicts-strings/data/employees.csv", newline="") as f:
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