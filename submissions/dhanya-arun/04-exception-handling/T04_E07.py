# T04-E07 - Ask until valid
#
# Write `read_int(prompt, low, high, max_tries=3, read=input, out=print)` that asks for a whole number between `low` and `high`. Each time it asks, call `out(prompt)` (print the prompt on its own line), then `read()` to get the text. Messages: `Not a whole number, try again` for text that is not an integer, `Must be between <low> and <high>` for an out-of-range number. After `max_tries` invalid answers raise your own `TooManyAttemptsError`. Return the number as soon as it is valid.
#
# Main program: read an age (0 to 120) and print `Age accepted: <age>`. Then ask for a month (1 to 12) inside `try`; if `TooManyAttemptsError` is raised print `Giving up: too many invalid attempts`.


class TooManyAttemptsError(Exception):
    pass


def read_int(prompt, low, high, max_tries=3, read=input, out=print):
    attempts = 0

    while attempts < max_tries:

        out(prompt)
        value = read()

        try:
            number = int(value)

        except ValueError:
            out("Not a whole number, try again")
            attempts += 1

        else:
            if low <= number <= high:
                return number

            else:
                out(f"Must be between {low} and {high}")
                attempts += 1

    raise TooManyAttemptsError()


if __name__ == "__main__":

    age = read_int("Enter age (0-120):", 0, 120)
    print(f"Age accepted: {age}")

    try:
        month = read_int("Enter month (1-12):", 1, 12)

    except TooManyAttemptsError:
        print("Giving up: too many invalid attempts")
