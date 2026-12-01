import random


def check_guess(secret, guess):
    if guess < secret:
        return "low"
    if guess > secret:
        return "high"
    return "correct"


def main():
    random.seed(42)
    secret = random.randint(1, 100)
    attempts = 0

    while attempts < 7:
        text = input()
        try:
            guess = int(text)
        except ValueError:
            print("Please enter a whole number")
            continue

        if not 1 <= guess <= 100:
            print("Out of range, use 1 to 100")
            continue

        attempts += 1
        result = check_guess(secret, guess)
        if result == "correct":
            print(
                f"Guess {attempts}: {guess} is correct! "
                f"Solved in {attempts} attempts"
            )
            return

        print(f"Guess {attempts}: {guess} is too {result}")

    print(f"Out of attempts. The number was {secret}")


if __name__ == "__main__":
    main()
