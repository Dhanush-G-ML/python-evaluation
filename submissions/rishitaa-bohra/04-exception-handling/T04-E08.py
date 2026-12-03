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
    data_path = BASE_DIR / "exercises/04-exception-handling/data/readings.txt"
    with open(data_path, "r") as f:
        lines = f.readlines()

    values = process_readings(lines, logger)

    avg = average(values, logger)
    if avg is not None:
        print(f"Average: {avg:.2f}")

    # Trigger error case
    average([], logger)

    with open("output/readings.log", "r") as f:
        log_lines = len(f.readlines())

    print(f"Lines in log file: {log_lines}")


if __name__ == "__main__":
    main()
