import re


def starts_with_number(text):
    return re.match(r"\d+", text) is not None


def first_number(text):
    result = re.search(r"\d+", text)

    if result:
        return int(result.group())

    return None


def is_whole_number(text):
    return re.fullmatch(r"\d+", text) is not None


if __name__ == "__main__":
    samples = ["42 apples", "apples 42", "42", "forty-two", ""]

    for text in samples:
        match_result = starts_with_number(text)
        search_result = first_number(text)
        fullmatch_result = is_whole_number(text)

        print(
            f"{repr(text):<12} "
            f"match={str(match_result):<5} "
            f"search={str(search_result):<5} "
            f"fullmatch={fullmatch_result}"
        )
