from pathlib import Path

def group_by_length(words):
    groups ={}

    for word in set(words):
        length = len(word)
        groups.setdefault(length, []).append(word)

    for length in groups:
        groups[length].sort()

    return groups

def main():
    words = Path("data/words.txt").read_text().split()

    groups = group_by_length(words)

    for length in sorted(groups):
        print(f"{length}: {', '.join(groups[length])}")

if __name__ == "__main__":
    main()