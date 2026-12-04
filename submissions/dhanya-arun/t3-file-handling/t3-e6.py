from pathlib import Path


def build_tree(base):
    base = Path(base)

    files = [
        base / "reports" / "2026" / "march" / "summary.txt",
        base / "reports" / "2026" / "march" / "details.csv",
        base / "reports" / "2026" / "april" / "summary.txt",
        base / "reports" / "archive" / "readme.md",
    ]

    for file in files:
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(
            f"placeholder for {file.name}\n",
            encoding="utf-8"
        )


def list_files(base):
    base = Path(base)

    return sorted(
        str(path.relative_to(base)).replace("\\", "/")
        for path in base.rglob("*")
        if path.is_file()
    )


def count_by_suffix(paths):
    counts = {}

    for path in paths:
        suffix = Path(path).suffix
        counts[suffix] = counts.get(suffix, 0) + 1

    return dict(sorted(counts.items()))


def main():
    base = Path("output/tree")

    build_tree(base)

    files = list_files(base)

    for file in files:
        print(file)

    print(f"By suffix: {count_by_suffix(files)}")

    target = (
        base
        / "reports"
        / "2026"
        / "march"
        / "summary.txt"
    )

    print(f"name: {target.name}")
    print(f"stem: {target.stem}")
    print(f"suffix: {target.suffix}")
    print(f"parent: {target.parent.name}")

    new_target = target.with_suffix(".bak")
    target.rename(new_target)

    print(
        f"renamed to: {new_target.name} | "
        f"old exists: {target.exists()}"
    )

    txt_files_left = sum(
        1
        for path in base.rglob("*.txt")
        if path.is_file()
    )

    print(f"txt files left: {txt_files_left}")


if __name__ == "__main__":
    main()