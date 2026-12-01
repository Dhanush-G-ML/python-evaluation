def tree_lines(tree, depth=0):
    lines = []

    for name, value in tree.items():
        indent = " " * depth

        if isinstance(value, dict):
            lines.append(f"{indent}{name}/")
            lines.extend(tree_lines(value, depth + 1))
        else:
            lines.append(f"{indent}{name} ({value})")

    return lines


def total_size(tree):
    total = 0

    for value in tree.values():
        if isinstance(value, dict):
            total += total_size(value)
        else:
            total += value

    return total


def count_files(tree):
    count = 0

    for value in tree.values():
        if isinstance(value, dict):
            count += count_files(value)
        else:
            count += 1

    return count


def find_files(tree, extension, prefix=""):
    matches = []

    for name, value in tree.items():
        path = f"{prefix}/{name}" if prefix else name

        if isinstance(value, dict):
            matches.extend(find_files(value, extension, path))
        else:
            if name.endswith(extension):
                matches.append(path)

    return matches


def folder_depth(tree):
    max_sub_depth = 0

    for value in tree.values():
        if isinstance(value, dict):
            max_sub_depth = max(max_sub_depth, folder_depth(value))

    return 1 + max_sub_depth


TREE = {
    "project": {
        "README.md": 1200,
        "src": {
            "main.py": 3400,
            "utils.py": 800,
            "pkg": {
                "__init__.py": 0,
                "core.py": 5200
            },
        },
        "tests": {
            "test_main.py": 1500
        },
        "docs": {},
    }
}

print("\n".join(tree_lines(TREE)))
print(total_size(TREE))
print(count_files(TREE))
print(find_files(TREE, ".py"))
print(find_files(TREE, ".md"))
print(folder_depth(TREE))
print(total_size(TREE["project"]["src"]))