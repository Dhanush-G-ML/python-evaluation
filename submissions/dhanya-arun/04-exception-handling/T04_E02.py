# T04-E02 - Parse sensor readings
#
# `data/readings.txt` holds temperature readings, one per line, but some lines are not numbers. Write `parse_readings(lines)` that returns `(values, bad)`: `values` is a list of floats, `bad` is a list of `(line_number, text)` for lines that cannot be converted (line numbers start at 1; text is stripped). Print: the number of lines, the number of valid readings, the list of invalid line numbers, each invalid line as `  line <n>: <text as repr>`, the average with two decimals, and the minimum and maximum.

from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]
path = BASE_DIR / "exercises/04-exception-handling/data/readings.txt"

def parse_readings(lines):
    values = []
    bad = []

    for line_number, line in enumerate(lines, start=1):
        text = line.strip()

        try:
            values.append(float(text))
        except ValueError:
            bad.append((line_number, text))

    return values, bad


def main():

    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    values, bad = parse_readings(lines)

    print(f"Lines: {len(lines)}")
    print(f"Valid: {len(values)}")

    invalid_numbers = [line_no for line_no, _ in bad]
    print(f"Invalid lines: {invalid_numbers}")

    for line_no, text in bad:
        print(f" line {line_no}: {text!r}")

    average = sum(values) / len(values)

    print(f"Average: {average:.2f}")
    print(f"Min: {min(values)} Max: {max(values)}")


if __name__ == "__main__":
    main()