#i dont understand this

import sys
import string


def word_stats(text):
    lines = [line for line in text.splitlines() if line.strip()]

    words = []
    counts = {}
    longest = ""

    for line in lines:
        for word in line.split():
            w = word.strip(string.punctuation).lower()

            if w:
                words.append(w)
                counts[w] = counts.get(w, 0) + 1

                if len(w) > len(longest):
                    longest = w

    top = sorted(counts.items(),
                 key=lambda kv: (-kv[1], kv[0]))[:3]

    return {
        "lines": len(lines),
        "words": len(words),
        "unique": len(counts),
        "longest": longest,
        "top": top
    }


text = sys.stdin.read()
result = word_stats(text)

print(f"Lines: {result['lines']}")
print(f"Words: {result['words']}")
print(f"Unique words: {result['unique']}")
print(f"Longest word: {result['longest']}")
print("Most common:")

for word, count in result["top"]:
    print(f" {word}: {count}")