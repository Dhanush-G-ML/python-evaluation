# T04-E01 - Safe division
#
# Read lines from standard input until the input ends; skip blank lines. Each line should hold two numbers separated by a space. Write `divide_line(line)` that returns a message string:
#
# - Normal case: `<a> / <b> = <result>` using `:g` formatting for all three numbers (so `10.0` shows as `10`).
# - Division by zero: `Cannot divide by zero`.
# - Anything else wrong (not numbers, or not exactly two items): `Invalid input: expected two numbers`.
#
# Use `try`, specific `except` clauses and `else`; do not use a bare `except:`. Print the message for every line.

def divide_line(line):
    try:
        a, b= map(float, line.split())

        if b==0:
            return "Cannot divide by 0"

        result = a/b
        return f"{a:g}/{b:g} = {result:g}"

    except:
        return "Invalid Input: Expected two numbers"

print("Enter two numbers")

while True:
    try:
        line= input()
        print(divide_line(line))

    except OSError:
        break