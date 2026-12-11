# T04-E04 - try, except, else, finally
#
# Write `read_first_line(path)` that returns `(first_line, steps)`. `steps` is a list of strings recording the blocks that ran, in order: `try: opening file`, then either `except: file not found` (when the file is missing, and the result is `None`) or `else: read succeeded`, and always `finally: always runs` at the end. Also write `finally_before_return()` whose `try` block does `return "value from try", log` and whose `finally` block appends `finally ran before return` to `log`.
#
# Main program: run `read_first_line` on `data/readings.txt` and on `data/nope.txt` and print the result and each step (indented two spaces), then print the value and log from `finally_before_return()` as `value | log`.

import os
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]
 
def read_first_line(path):
    steps = []
    result = None
    f = None
 
    try:
        steps.append("try: opening file")
        f = open(path, "r")
    except FileNotFoundError:
        steps.append("except: file not found")
    else:
        steps.append("else: read succeeded")
        result = f.readline().strip()
    finally:
        steps.append("finally: always runs")
        if f is not None:
            f.close()
 
    return result, steps
 
 
def finally_before_return():
    log = []
 
    try:
        return "value from try", log
    finally:
        log.append("finally ran before return")
 
 
data_path = BASE_DIR / "exercises/04-exception-handling/data/readings.txt"
data_path.parent.mkdir(parents=True, exist_ok=True)
 
with open(data_path, "w") as f:
    f.write("21.5\n")
 
 
res1, steps1 = read_first_line(data_path)
print(f"existing file: result={res1!r}")
 
for step in steps1:
    print(f" {step}")
 
 
res2, steps2 = read_first_line(data_path.parent / "nope.txt")
print(f"missing file: result={res2!r}")
 
for step in steps2:
    print(f" {step}")
 
 
val, log = finally_before_return()
print(f"{val} | {log}")