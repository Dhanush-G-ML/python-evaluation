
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
