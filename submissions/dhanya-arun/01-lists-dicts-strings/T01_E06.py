# T01-E06 - Group words by length
#
# Read `data/words.txt` (one word per line). Write `group_by_length(words)` that returns a dictionary mapping word length to a sorted list of the unique words of that length. Print one line per length in increasing order: `length: word1, word2, ...`.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

def group_by_length(words):
    groups ={}

    for word in set(words):
        length = len(word)
        groups.setdefault(length, []).append(word)

    for length in groups:
        groups[length].sort()

    return groups

def main():
    words = Path(BASE_DIR/"exercises/01-lists-dicts-strings/data/words.txt").read_text().split()

    groups = group_by_length(words)

    for length in sorted(groups):
        print(f"{length}: {', '.join(groups[length])}")

if __name__ == "__main__":
    main()