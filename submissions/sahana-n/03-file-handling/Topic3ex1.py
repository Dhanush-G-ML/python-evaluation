from pathlib import Path


def file_stats(path):
  
    lines = 0
    words = 0
    characters = 0
    blank = 0

    with open(path, encoding="utf-8") as f:
        for line in f:
            lines += 1
            text = line.rstrip("\n\r")
            if text.strip() == "":
                blank += 1
            words += len(text.split())
            characters += len(text)

    return {
        "lines": lines,
        "words": words,
        "characters": characters,
        "blank": blank,
    }


def main() -> None:
    path = Path("data/notes.txt")

    # Print the first 5 lines with right-aligned line numbers.
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            if line_no > 5:
                break
            text = line.rstrip("\n\r")
            print(f"{line_no:>3}: {text}".rstrip())

    stats = file_stats(path)
    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Characters: {stats['characters']}")
    print(f"Blank lines: {stats['blank']}")


if __name__ == "__main__":
    main()
