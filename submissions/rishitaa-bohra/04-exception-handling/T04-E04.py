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
