# T05-E03 - Write JSON to a file
#
# Write `save_json(path, obj)` (creates the parent folder, writes with `indent=2` and `ensure_ascii=False`, UTF-8, and a final newline) and `load_json(path)`. Save the list below to `output/students.json`, print the file content, print whether loading it back gives an equal list (`Round trip equal: True`), then show the difference between `ensure_ascii` settings for the text `"Zoë"` (`ASCII-escaped:` and `Readable:` lines).


import json
from pathlib import Path


def save_json(path, obj):
    path = Path(path)

    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":

    students = [
        {"id": 1, "name": "Zoë Martin", "marks": [78, 82, 91], "passed": True},
        {"id": 2, "name": "José Alvarez", "marks": [55, 48, 60], "passed": True},
        {"id": 3, "name": "Li Wei", "marks": [30, 41, 25], "passed": False},
    ]

    save_json("output/students.json", students)

    with open("output/students.json", "r", encoding="utf-8") as f:
        print(f.read(), end="")

    loaded_students = load_json("output/students.json")

    print(f"Round trip equal: {loaded_students == students}")

    print(f"ASCII-escaped: {json.dumps('Zoë')}")
    print(f"Readable: {json.dumps('Zoë', ensure_ascii=False)}")

