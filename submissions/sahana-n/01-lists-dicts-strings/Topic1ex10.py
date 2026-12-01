from collections import defaultdict
from pathlib import Path


def group_anagrams(words):
    groups_by_letters = defaultdict(list)

    for word in set(words):
        groups_by_letters["".join(sorted(word))].append(word)

    groups = [sorted(group) for group in groups_by_letters.values() if len(group) >= 2]
    return sorted(groups, key=lambda group: (-len(group), group[0]))


def main():
    words_path = Path(__file__).parent / "data" / "words.txt"
    with words_path.open(encoding="utf-8") as words_file:
        words = [word.strip() for word in words_file]

    groups = group_anagrams(words)
    print(f"groups: {len(groups)}")
    for group in groups:
        print(f"{len(group)}: {' '.join(group)}")

    if groups:
        largest = groups[0]
        print(f"largest: {largest[0]} ... {len(largest)} words")
    else:
        print("largest: none 0 words")


if __name__ == "__main__":
    main()
