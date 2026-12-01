from pathlib import Path


def build_tree(base):
    files = [
        base / "reports" / "2026" / "march" / "summary.txt",
        base / "reports" / "2026" / "march" / "details.csv",
        base / "reports" / "2026" / "april" / "summary.txt",
        base / "reports" / "archive" / "readme.md",
    ]

    for file_path in files:
        file_path.parent.mkdir(parents=True, exist_ok=True)

        if not file_path.exists():
            file_path.write_text(f"placeholder for {file_path.name}\n")


def list_files(base):
    return sorted(
        p.relative_to(base).as_posix()
        for p in base.rglob("*")
        if p.is_file()
    )


def count_by_suffix(paths):
    counts = {}

    for path_str in paths:
        suffix = Path(path_str).suffix
        counts[suffix] = counts.get(suffix, 0) + 1

    return dict(sorted(counts.items()))


def main():
    base = Path("output/tree")

    build_tree(base)

    files = list_files(base)

    for file in files:
        print(file)

    print("By suffix:", count_by_suffix(files))

    target = base / "reports" / "2026" / "march" / "summary.txt"

    print("name:", target.name)
    print("stem:", target.stem)
    print("suffix:", target.suffix)
    print("parent:", target.parent.name)

    new_path = target.with_suffix(".bak")
    target.rename(new_path)

    print(
        f"renamed to: {new_path.name} | old exists: {target.exists()}"
    )

    txt_count = sum(
        1
        for p in base.rglob("*.txt")
        if p.is_file()
    )

    print(f"txt files left: {txt_count}")


if __name__ == "__main__":
    main()