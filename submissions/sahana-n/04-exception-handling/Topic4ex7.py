class TooManyAttemptsError(Exception):
    pass


def read_int(prompt, low, high, max_tries=3, read=input, out=print):
    tries = 0

    while True:
        out(prompt)
        text = read()

        try:
            value = int(text)

        except ValueError:
            out("Not a whole number, try again")
            tries += 1

        else:
            if low <= value <= high:
                return value

            out(f"Must be between {low} and {high}")
            tries += 1

        if tries >= max_tries:
            raise TooManyAttemptsError()


def main():
    age = read_int("Enter age (0-120):", 0, 120)
    print(f"Age accepted: {age}")

    try:
        month = read_int("Enter month (1-12):", 1, 12)
        print(f"Month accepted: {month}")

    except TooManyAttemptsError:
        print("Giving up: too many invalid attempts")


if __name__ == "__main__":
    main()