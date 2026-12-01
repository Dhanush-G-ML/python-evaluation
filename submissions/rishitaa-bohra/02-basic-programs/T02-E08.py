
import random

def check_guess(secret, guess):
    if guess < secret:
        return "low"
    elif guess > secret:
        return "high"
    else:
        return "correct"


random.seed(42)
secret = random.randint(1, 100)

attempts = 0

while attempts < 7:
    try:
        guess = int(input())
    except ValueError:
        print("Please enter a whole number")
        continue

    if guess < 1 or guess > 100:
        print("Out of range, use 1 to 100")
        continue
    attempts += 1
    result = check_guess(secret, guess)

    if result == "correct":
        print(f"Guess {attempts}: {guess} is correct! Solved in {attempts} attempts")
        break

    elif result == "low":
        print(f"Guess {attempts}: {guess} is too low")

    else:
        print(f"Guess {attempts}: {guess} is too high")

else:
    print(f"Out of attempts. The number was {secret}")
