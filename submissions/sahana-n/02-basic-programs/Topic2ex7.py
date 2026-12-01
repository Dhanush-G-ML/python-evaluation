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
