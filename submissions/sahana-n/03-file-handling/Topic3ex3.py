from pathlib import Path


def append_entry(path, text):
    with open(path, "a") as f:
        f.write(text + "\n")


def count_lines(path):
    if not path.exists():
        return 0

    with open(path, "r") as f:
        return sum(1 for _ in f)


def main():
    path = Path("output/journal.txt")

    # Create output directory if needed
    path.parent.mkdir(exist_ok=True)

    # Delete file if it exists
    path.unlink(missing_ok=True)

    print("Lines before:", count_lines(path))

    append_entry(path, "Started the course")
    append_entry(path, "Finished file exercises")
    append_entry(path, "Reviewed CSV handling")

    print("Lines after first run:", count_lines(path))

    append_entry(path, "Added one more entry")

    print("Lines after append:", count_lines(path))

    print(path.read_text(), end="")


if __name__ == "__main__":
    main()