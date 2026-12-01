from pathlib import Path


def group_anagrams(words):
    groups = {}

    for word in set(words):  # remove duplicates
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)

    result = [
        sorted(group)
        for group in groups.values()
        if len(group) >= 2
    ]

    return sorted(result, key=lambda g: (-len(g), g[0]))


def main():
    words = Path("C:/Users/Rishitaa.Bohra/Downloads/Python Training -Interns/Python Training -Interns/01-lists-dicts-strings/data/words.txt").read_text().split()

    groups = group_anagrams(words)

    print(f"groups: {len(groups)}")

    for group in groups:
        print(f"{len(group)}: {' '.join(group)}")

    largest = groups[0]
    print(f"largest: {largest[0]} ... {len(largest)} words")


if __name__ == "__main__":
    main()