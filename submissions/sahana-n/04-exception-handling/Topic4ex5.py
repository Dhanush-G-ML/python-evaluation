def validate_age(value):
    # bool is a subclass of int, so check it first
    if isinstance(value, bool):
        raise TypeError(
            f"age must be an int or a string, not {type(value).__name__}"
        )

    if isinstance(value, int):
        age = value

    elif isinstance(value, str):
        text = value.strip()

        if not text.isdigit():
            raise ValueError(
                f"age must be a whole number, got {value!r}"
            )

        age = int(text)

    else:
        raise TypeError(
            f"age must be an int or a string, not {type(value).__name__}"
        )

    if not (0 <= age <= 120):
        raise ValueError(
            f"age must be between 0 and 120, got {age}"
        )

    return age


def validate_password(password):
    problems = []

    if len(password) < 8:
        problems.append("at least 8 characters")

    if not any(ch.isdigit() for ch in password):
        problems.append("a digit")

    if not any(ch.isupper() for ch in password):
        problems.append("an upper-case letter")

    if problems:
        raise ValueError(
            "password needs " + ", ".join(problems)
        )

    return password


def attempt(check, value):
    try:
        result = check(value)
        return f"OK: {result!r}"

    except (TypeError, ValueError) as exc:
        return f"{type(exc).__name__}: {exc}"


def main():
    ages = (25, "42", "abc", -5, 130, 3.5, None)

    passwords = (
        "Secret123",
        "short",
        "alllowercase1",
        "NoDigitsHere",
    )

    for age in ages:
        print(f"age {age!r} -> {attempt(validate_age, age)}")

    for password in passwords:
        print(
            f"password {password!r} -> "
            f"{attempt(validate_password, password)}"
        )


if __name__ == "__main__":
    main()