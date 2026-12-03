def divide_line(line):
    try:
        a,b=line.split()
        r=int(a)/int(b)
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except ValueError:
        return "Invalid input: expected two numbers"
    else:
        return f"{int(a):g} / {int(b):g} = {r:g}"
    
lines = []

while True:
    try:
        line = input()
    except EOFError:
        break

    if not line.strip():
        continue

    lines.append(line)

for line in lines:
    print(divide_line(line))