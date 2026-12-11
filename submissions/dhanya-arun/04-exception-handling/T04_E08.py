# T04-E08 - Logging instead of print
#
# Process `data/readings.txt` with the `logging` module. Write `process_readings(lines, logger)` that returns the list of accepted floats and logs:
#
# - `WARNING` `line <n>: empty line` for blank lines.
# - `WARNING` `line <n>: not a number: <text as repr>` for lines that are not numbers.
# - `WARNING` `line <n>: reading <value> out of range` for values outside -20 to 60.
# - `DEBUG` `line <n>: accepted <value>` for good lines.
# - `INFO` `Processed <total> lines: <valid> valid, <skipped> skipped` at the end.
#
# Write `average(values, logger)` that returns the mean, or logs an `ERROR` `Could not compute average: <exception>` and returns `None` when there are no values (catch `ZeroDivisionError`).
#
# Set up a logger named `readings` with format `%(levelname)s:%(name)s:%(message)s`: a console handler showing `INFO` and above, and a file handler writing everything (`DEBUG` and above) to `output/readings.log`. In the main program print the average, call `average([], logger)` to show the error, and print the number of lines in the log file.

import logging
import os
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parents[3]

def process_readings(lines, logger):
    values = []
    skipped = 0

    for n, line in enumerate(lines, start=1):
        text = line.strip()

        if not text:
            logger.warning(f"line {n}: empty line")
            skipped += 1
            continue

        try:
            value = float(text)
        except ValueError:
            logger.warning(f"line {n}: not a number: {text!r}")
            skipped += 1
            continue

        if value < -20 or value > 60:
            logger.warning(f"line {n}: reading {value} out of range")
            skipped += 1
            continue

        logger.debug(f"line {n}: accepted {value}")
        values.append(value)

    logger.info(
        f"Processed {len(lines)} lines: {len(values)} valid, {skipped} skipped"
    )

    return values


def average(values, logger):
    try:
        return sum(values) / len(values)
    except ZeroDivisionError as e:
        logger.error(f"Could not compute average: {e}")
        return None

def setup_logger():
    os.makedirs("output", exist_ok=True)

    logger = logging.getLogger("readings")
    logger.setLevel(logging.DEBUG)

    logger.handlers.clear()

    formatter = logging.Formatter(
        "%(levelname)s:%(name)s:%(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(
        "output/readings.log",
        mode="w"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

def main():
    logger = setup_logger()

    path = BASE_DIR / "exercises/04-exception-handling/data/readings.txt"
    with open(path, "r") as f:
        lines = f.readlines()

    values = process_readings(lines, logger)

    avg = average(values, logger)
    if avg is not None:
        print(f"Average: {avg:.2f}")

    average([], logger)

    with open("output/readings.log", "r") as f:
        log_lines = len(f.readlines())

    print(f"Lines in log file: {log_lines}")


if __name__ == "__main__":
    main()