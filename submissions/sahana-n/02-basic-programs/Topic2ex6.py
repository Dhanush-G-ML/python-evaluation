import string
import sys


def word_stats(text):
    counts = {}
    words = []

    for raw_word in text.split():
        word = raw_word.lower().strip(string.punctuation)
        if word:
            words.append(word)
            counts[word] = counts.get(word, 0) + 1

    return {
        "lines": sum(1 for line in text.splitlines() if line.strip()),
        "words": len(words),
        "unique": len(counts),
        "longest": max(words, key=len) if words else "",
        "top": sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:3],
    }


def main():
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    stats = word_stats(text)
    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Unique words: {stats['unique']}")
    print(f"Longest word: {stats['longest']}")
    print("Most common:")
    for word, count in stats["top"]:
        print(f"  {word}: {count}")


if __name__ == "__main__":
    main()
