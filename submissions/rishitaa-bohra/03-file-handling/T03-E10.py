from pathlib import Path
import shutil


class RotatingLog:
    def __init__(self, path, max_lines=10, backups=3):
        self.path = Path(path)
        self.max_lines = max_lines
        self.backups = backups

        self.path.parent.mkdir(parents=True, exist_ok=True)

        if self.path.exists():
            with self.path.open("r", encoding="utf-8") as f:
                self.line_count = sum(1 for _ in f)
        else:
            self.line_count = 0

    def rotate(self):
        oldest = Path(f"{self.path}.{self.backups}")
        if oldest.exists():
            oldest.unlink()

        for i in range(self.backups - 1, 0, -1):
            src = Path(f"{self.path}.{i}")
            dst = Path(f"{self.path}.{i + 1}")
            if src.exists():
                src.rename(dst)

        if self.path.exists():
            self.path.rename(f"{self.path}.1")

        self.line_count = 0

    def write(self, line):
        if self.line_count >= self.max_lines:
            self.rotate()

        with self.path.open("a", encoding="utf-8") as f:
            f.write(line + "\n")

        self.line_count += 1


def main():
    folder = Path("output/rotation")

    if folder.exists():
        shutil.rmtree(folder)

    folder.mkdir(parents=True, exist_ok=True)

    log = RotatingLog(
        "output/rotation/app.log",
        max_lines=10,
        backups=3
    )

    for i in range(1, 46):
        log.write(f"event {i:02d}")

    for path in sorted(folder.iterdir(), key=lambda p: p.name):
        if not path.is_file():
            continue

        lines = path.read_text(encoding="utf-8").splitlines()

        print(
            f"{path.name:<10} "
            f"lines={len(lines):>2} "
            f"first={lines[0]} "
            f"last={lines[-1]}"
        )


if __name__ == "__main__":
    main()