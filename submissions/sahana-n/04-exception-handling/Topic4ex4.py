def read_first_line(path):
    steps = []

    try:
        steps.append("try: opening file")

        with open(path, "r") as f:
            first_line = f.readline().strip()

    except FileNotFoundError:
        steps.append("except: file not found")
        return None, steps

    else:
        steps.append("else: read succeeded")
        return first_line, steps

    finally:
        steps.append("finally: always runs")


def finally_before_return():
    log = []

    try:
        return "value from try", log
    finally:
        log.append("finally ran before return")


def main():
    result, steps = read_first_line("data/readings.txt")

    print(f"existing file: result='{result}'")
    for step in steps:
        print(" " + step)

    result, steps = read_first_line("data/nope.txt")

    print(f"missing file: result={result}")
    for step in steps:
        print(" " + step)

    value, log = finally_before_return()
    print(f"{value} | {log}")


if __name__ == "__main__":
    main()