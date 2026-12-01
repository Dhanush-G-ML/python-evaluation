
from collections import deque, defaultdict
from pathlib import Path


def count_levels(path):
    counts = defaultdict(int)

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            level = line.split()[2].strip("[]")
            counts[level] += 1

    return dict(counts)


def first_line_with(path, level):
    with open(path, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            current_level = line.split()[2].strip("[]")

            if current_level == level:
                return line_number

    return None


def tail(path, n):
    if n <= 0:
        return []

    with open(path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n\r") for line in deque(f, maxlen=n)]


def write_big_log(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for i in range(1, lines + 1):
            level = "ERROR" if i % 10 == 0 else "INFO"
            f.write(f"2026-03-14 00:00:00 [{level}] line {i}\n")


# Main program
src = r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns\Python Training -Interns\03-file-handling\data\server.log"

for level, count in sorted(count_levels(src).items()):
    print(f"{level:<8}{count:>3}")

print("First ERROR on line:", first_line_with(src, "ERROR"))

print("Last 3 lines:")
for line in tail(src, 3):
    print("  " + line)

big_path = Path("output/big.log")
big_path.parent.mkdir(parents=True, exist_ok=True)

write_big_log(big_path, 200000)

print("Big file:", count_levels(big_path))
print("Last big line:", tail(big_path, 1)[0])

big_path.unlink()
