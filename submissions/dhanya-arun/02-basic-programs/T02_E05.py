# T02-E05 - Palindrome checker
#
# Write `is_palindrome(text)` that ignores case, spaces and punctuation (only letters and digits count). Read lines until the input ends, skip blank lines, and print `'<line>' -> yes` or `'<line>' -> no` (the line printed with `repr`, so the quotes show).

import sys

def is_palindrome(text):
    cleaned = [character.lower() for character in text if character.isalnum()]
    return cleaned == cleaned[::-1]


def main():
    for raw_line in sys.stdin:
        line = raw_line.rstrip("\r\n")
        if not line.strip():
            continue

        result = "yes" if is_palindrome(line) else "no"
        print(f"{line!r} -> {result}")


if __name__ == "__main__":
    main()
