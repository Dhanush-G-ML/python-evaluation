
import json
from pathlib import Path


def save_json(path, obj):
    path = Path(path)

    # Create parent folders if they don't exist
    path.parent.mkdir(parents=True, exist_ok=True)

    # Write JSON to the file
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

    # Save the students list
    save_json("output/students.json", students)

    # Read and print file contents
    with open("output/students.json", "r", encoding="utf-8") as f:
        print(f.read(), end="")

    # Load JSON and compare
    loaded_students = load_json("output/students.json")

    print(f"Round trip equal: {loaded_students == students}")

    # Compare ensure_ascii settings
    print(f"ASCII-escaped: {json.dumps('Zoë')}")
    print(f"Readable: {json.dumps('Zoë', ensure_ascii=False)}")

