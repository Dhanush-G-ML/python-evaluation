def risky_calls():
    return [
        ("int('abc')", lambda: int("abc")),
        ("[1, 2, 3][5]", lambda: [1, 2, 3][5]),
        ("{'a': 1}['b']", lambda: {"a": 1}["b"]),
        ("10 / 0", lambda: 10 / 0),
        ("open('missing_file.txt')", lambda: open("missing_file.txt")),
        ("'5' + 5", lambda: "5" + 5),
        ("None.upper()", lambda: None.upper()),
    ]


def describe(func):
    try:
        func()
        return "no error"
    except Exception as exc:
        return f"{type(exc).__name__}: {exc}"


def main():
    for label, func in risky_calls():
        print(f"{label:<26} -> {describe(func)}")

    print(
        "KeyError is a LookupError:",
        issubclass(KeyError, LookupError)
    )

    print(
        "IndexError is a LookupError:",
        issubclass(IndexError, LookupError)
    )

    print(
        "ZeroDivisionError is an ArithmeticError:",
        issubclass(ZeroDivisionError, ArithmeticError)
    )

    print(
        "FileNotFoundError is an OSError:",
        issubclass(FileNotFoundError, OSError)
    )


if __name__ == "__main__":
    main()