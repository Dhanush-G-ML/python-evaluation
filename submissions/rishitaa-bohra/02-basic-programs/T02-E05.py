import sys

def is_palindrome(text):
    cleaned=""
    #cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    for i in text:
        if i.isalnum():
            cleaned=cleaned+i
    return cleaned == cleaned[::-1]

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    print(f"{line!r} -> {'yes' if is_palindrome(line) else 'no'}")
