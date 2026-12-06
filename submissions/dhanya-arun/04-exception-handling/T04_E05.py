# T04-E05 - Validate input by raising
#
# Write two validators that raise exceptions instead of returning flags.
#
# `validate_age(value)`: accepts an `int`, or a string of digits (surrounding spaces allowed); returns an `int`. Raise `TypeError` for any other type (floats, `None`, `bool`, lists). Raise `ValueError` with the message `age must be a whole number, got <repr>` for non-numeric text, and `age must be between 0 and 120, got <n>` for out-of-range numbers (a string like `"-5"` is not a whole number).
#
# `validate_password(password)`: needs at least 8 characters, a digit and an upper-case letter. Raise one `ValueError` listing all missing requirements, for example `password needs at least 8 characters, a digit, an upper-case letter`.
#
# Write `attempt(check, value)` that returns `OK: <result as repr>` or `<ExceptionName>: <message>`. Print the results in the format shown.


def validate_age(value):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise TypeError(
            f"age must be an int or a string, not {type(value).__name__}"
        )

    if isinstance(value, str):
        value = value.strip()

        if not value.isdigit():
            raise ValueError(
                f"age must be a whole number, got {repr(value)}"
            )

        value = int(value)

    if value < 0 or value > 120:
        raise ValueError(
            f"age must be between 0 and 120, got {value}"
        )

    return value


def validate_password(password):
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    problems = []

    if len(password) < 8:
        problems.append("at least 8 characters")

    if not any(char.isdigit() for char in password):
        problems.append("a digit")

    if not any(char.isupper() for char in password):
        problems.append("an upper-case letter")

    if problems:
        raise ValueError("password needs " + ", ".join(problems))

    return password


def attempt(check, value):
    try:
        result = check(value)
        return f"OK: {result!r}"

    except (TypeError, ValueError) as exc:
        return f"{type(exc).__name__}: {exc}"


if __name__ == "__main__":

    ages = (25, "42", "abc", -5, 130, 3.5, None)
    passwords = ("Secret123", "short", "alllowercase1", "NoDigitsHere")

    for age in ages:
        print(f"age {age!r:<8} -> {attempt(validate_age, age)}")

    for password in passwords:
        print(f"password {password!r:<16} -> {attempt(validate_password, password)}")