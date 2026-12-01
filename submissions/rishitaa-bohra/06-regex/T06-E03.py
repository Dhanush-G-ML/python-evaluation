import re


def collapse_spaces(text):
    return re.sub(r'\s+', ' ', text).strip()


def mask_numbers(text):
    def replace(match):
        number = match.group()
        return '*' * (len(number) - 4) + number[-4:]

    return re.sub(r'\d{6,}', replace, text)


def camel_to_snake(name):
    return re.sub(r'([A-Z])', lambda match: '_' + match.group(1).lower(), name).lstrip('_')


def censor(text, words):
    for word in words:
        pattern = r'\b' + re.escape(word) + r'\b'
        text = re.sub(
            pattern,
            lambda match: '*' * len(match.group()),
            text,
            flags=re.IGNORECASE
        )
    return text


if __name__ == "__main__":
    print(repr(collapse_spaces("  too    many \t spaces\n here  ")))

    print(mask_numbers("Call 9876543210 or card 4111111111111111, ref 12345"))

    for name in ["userFirstName", "HTTPResponse", "simple"]:
        print(f"{name} -> {camel_to_snake(name)}")

    print(censor(
        "That was a Bad idea, a really BAD one, not badminton.",
        ["bad", "idea"]
    ))