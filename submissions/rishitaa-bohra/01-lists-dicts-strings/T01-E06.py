from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3]
 

def group_by_length(words):
    groups = {}

    for word in set(words):  # remove duplicates
        groups.setdefault(len(word), []).append(word)

    for length in groups:
        groups[length] = sorted(groups[length])

    return groups


def main():
    words = Path(BASE_DIR/"exercises/01-lists-dicts-strings/data/words.txt").read_text().split()

    groups = group_by_length(words)

    for length in sorted(groups):
        print(f"{length}: {', '.join(groups[length])}")


if __name__ == "__main__":
    main()
