import logging
import sys
from pathlib import Path


def setup_logger(log_file):
    logger = logging.getLogger("readings")

    # Prevent duplicate handlers if called again
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        "%(levelname)s:%(name)s:%(message)s"
    )

    # Console: INFO and above
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # File: DEBUG and above
    file_handler = logging.FileHandler(
        log_file,
        mode="w",
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


def process_readings(lines, logger):
    values = []

    total = 0
    skipped = 0

    for lineno, line in enumerate(lines, start=1):
        total += 1

        text = line.strip()

        if not text:
            logger.warning("line %d: empty line", lineno)
            skipped += 1
            continue

        try:
            value = float(text)

        except ValueError:
            logger.warning(
                "line %d: not a number: %r",
                lineno,
                text
            )
            skipped += 1
            continue

        if not (-20 <= value <= 60):
            logger.warning(
                "line %d: reading %s out of range",
                lineno,
                value
            )
            skipped += 1
            continue

        logger.debug(
            "line %d: accepted %s",
            lineno,
            value
        )

        values.append(value)

    logger.info(
        "Processed %d lines: %d valid, %d skipped",
        total,
        len(values),
        skipped
    )

    return values


def average(values, logger):
    try:
        return sum(values) / len(values)

    except ZeroDivisionError as exc:
        logger.error(
            "Could not compute average: %s",
            exc
        )
        return None


def main():
    Path("output").mkdir(exist_ok=True)

    log_path = "output/readings.log"

    logger = setup_logger(log_path)

    with open("data/readings.txt", "r") as f:
        values = process_readings(f, logger)

    avg = average(values, logger)
    print(f"Average: {avg:.2f}")

    average([], logger)

    with open(log_path, "r", encoding="utf-8") as f:
        line_count = sum(1 for _ in f)

    print(f"Lines in log file: {line_count}")


if __name__ == "__main__":
    main()
