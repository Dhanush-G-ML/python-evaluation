# T02-E07 - Simple menu program
#
# Write a calculator that shows a menu and repeats until the user chooses Quit. Print the menu exactly as shown each time, then read the choice (no prompt text). For choices 1 to 4 read two more lines (the two numbers). Behaviour:
#
# - `5` prints `Goodbye` and ends the program.
# - Any other choice prints `Invalid choice` and shows the menu again.
# - If either number is not a valid number, print `Not a number` and show the menu again.
# - Division by zero prints `Cannot divide by zero`.
# - Otherwise print `Result: <value>` formatted with `:g` (so 8.0 shows as `8`).
#
# Put the arithmetic in `calculate(op, a, b)` which returns `None` for division by zero.

def calculate(op, a, b):
    operation = str(op)

    if operation == "1":
        return a + b
    if operation == "2":
        return a - b
    if operation == "3":
        return a * b
    if operation == "4":
        return None if b == 0 else a / b

    raise ValueError(f"Unknown operation: {op}")


def print_menu():
    print("--- Calculator ---")
    print("1) Add")
    print("2) Subtract")
    print("3) Multiply")
    print("4) Divide")
    print("5) Quit")


def main():
    while True:
        print_menu()
        choice = input()

        if choice == "5":
            print("Goodbye")
            break
        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice")
            continue

        a_text = input()
        b_text = input()
        try:
            a = float(a_text)
            b = float(b_text)
        except ValueError:
            print("Not a number")
            continue

        result = calculate(choice, a, b)
        if result is None:
            print("Cannot divide by zero")
        else:
            print(f"Result: {result:g}")


if __name__ == "__main__":
    main()
