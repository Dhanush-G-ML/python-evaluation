import csv
from pathlib import Path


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
    csv_path = Path(__file__).parent / "data" / "employees.csv"
    with csv_path.open(newline="", encoding="utf-8") as employees_file:
        rows = list(csv.DictReader(employees_file))

    summaries = summarize(rows)
    print(f"{'Department':<12}{'Count':>6}{'Average':>12}  Top earner")
    for department in sorted(summaries):
        summary = summaries[department]
        print(
            f"{department:<12}{summary['count']:>6}"
            f"{summary['average']:>12.2f}  {summary['top']}"
        )


if __name__ == "__main__":
    main()
