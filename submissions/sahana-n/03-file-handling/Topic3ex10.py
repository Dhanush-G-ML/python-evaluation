from pathlib import Path


class RotatingLog:
    def __init__(self, path, max_lines=10, backups=3):
        self.path = Path(path)
        self.max_lines = max_lines
        self.backups = backups

        self.path.parent.mkdir(parents=True, exist_ok=True)

        if self.path.exists():
            with open(self.path, "r") as f:
                self.count = sum(1 for _ in f)
        else:
            self.count = 0

    def rotate(self):
        # Remove oldest backup if it exists
        oldest = self.path.with_name(f"{self.path.name}.{self.backups}")
        if oldest.exists():
            oldest.unlink()

        # Move backups: .2 -> .3, .1 -> .2, etc.
        for i in range(self.backups - 1, 0, -1):
            src = self.path.with_name(f"{self.path.name}.{i}")
            dst = self.path.with_name(f"{self.path.name}.{i + 1}")

            if src.exists():
                src.replace(dst)

        # Move current log -> .1
        if self.path.exists():
            self.path.replace(
                self.path.with_name(f"{self.path.name}.1")
            )

        self.count = 0

    def write(self, line):
        if self.count >= self.max_lines:
            self.rotate()

        with open(self.path, "a") as f:
            f.write(line + "\n")

        self.count += 1


def main():
    folder = Path("output/rotation")

    if folder.exists():
        for p in folder.iterdir():
            p.unlink()
    else:
        folder.mkdir(parents=True)

    log = RotatingLog(
        folder / "app.log",
        max_lines=10,
        backups=3
    )

    for i in range(1, 46):
        log.write(f"event {i:02d}")

    for path in sorted(folder.iterdir()):
        with open(path, "r") as f:
            lines = [line.rstrip("\n") for line in f]

        print(
            f"{path.name:<10} "
            f"lines={len(lines):2d} "
            f"first={lines[0]} "
            f"last={lines[-1]}"
        )


if __name__ == "__main__":
    main()