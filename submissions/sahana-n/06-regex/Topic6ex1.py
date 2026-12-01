import re


def starts_with_number(text):
    return re.match(r"\d+", text) is not None


def first_number(text):
    match = re.search(r"\d+", text)
    if match is None:
        return None
    return int(match.group())


def is_whole_number(text):
    return re.fullmatch(r"\d+", text) is not None


def main():
    samples = ["42 apples", "apples 42", "42", "forty-two", ""]
    for text in samples:
        match = starts_with_number(text)
        search = first_number(text)
        fullmatch = is_whole_number(text)
        print(f"{text!r:<12} match={match!s:<5} search={search!s:<5} fullmatch={fullmatch}")


if __name__ == "__main__":
    main()
