import json
from pathlib import Path


def save_json(path, obj):
    path = Path(path)

    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            obj,
            f,
            indent=2,
            ensure_ascii=False
        )
        f.write("\n")  # final newline


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    students = [
        {
            "id": 1,
            "name": "Zoë Martin",
            "marks": [78, 82, 91],
            "passed": True,
        },
        {
            "id": 2,
            "name": "José Alvarez",
            "marks": [55, 48, 60],
            "passed": True,
        },
        {
            "id": 3,
            "name": "Li Wei",
            "marks": [30, 41, 25],
            "passed": False,
        },
    ]

    path = Path("output/students.json")

    save_json(path, students)

    # Print file contents
    print(path.read_text(encoding="utf-8"), end="")

    # Round-trip check
    loaded = load_json(path)

    print("Round trip equal:", loaded == students)

    # ensure_ascii comparison
    print(
        "ASCII-escaped:",
        json.dumps("Zoë")
    )

    print(
        "Readable:",
        json.dumps("Zoë", ensure_ascii=False)
    )


if __name__ == "__main__":
    main()