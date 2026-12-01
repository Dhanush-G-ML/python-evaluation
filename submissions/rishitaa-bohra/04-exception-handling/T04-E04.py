import os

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

os.makedirs("data", exist_ok= True)
with open("data/readings.txt", "w") as f:
    f.write("21.5\n")

res1, steps1 = read_first_line("data/readings.txt")
print(f"existing file: result={res1!r}")
for step in steps1:
    print(f" {step}")

res2, steps2 = read_first_line("data/nope.txt")
print(f"existing file: result={res2!r}")
for step in steps2:
    print(f" {step}")

val, log = finally_before_return()
print(f"{val} | {log}")