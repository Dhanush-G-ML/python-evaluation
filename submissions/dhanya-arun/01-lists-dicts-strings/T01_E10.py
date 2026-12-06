# T01-E10 - Challenge: anagram groups
#
# Read `data/words.txt`. Write `group_anagrams(words)` that returns a list of groups, where each group is a sorted list of words that are anagrams of each other. Only keep groups with at least two words. Order the groups by size (largest first) and then alphabetically by their first word. Print the number of groups, then one line per group formatted `size: word1 word2 ...`, then a final line `largest: <first word> ... <size> words`.

from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

def group_anagrams(words):
    groups_by_letters = defaultdict(list)

    for word in set(words):
        groups_by_letters["".join(sorted(word))].append(word)

    groups = [sorted(group) for group in groups_by_letters.values() if len(group) >= 2]
    return sorted(groups, key=lambda group: (-len(group), group[0]))


def main():
    words_path = BASE_DIR / "exercises/01-lists-dicts-strings/data/words.txt"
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
