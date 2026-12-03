TREE = {
    "project": {
        "README.md": 1200,
        "src": {
            "main.py": 3400,
            "utils.py": 800,
            "pkg": {"__init__.py": 0, "core.py": 5200},
        },
        "tests": {"test_main.py": 1500},
        "docs": {},
    }
}

def tree_lines(tree, depth=0):
    lines = []

    for name, value in tree.items():
        indent = "  " * depth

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
    result = []

    for name, value in tree.items():
        path = f"{prefix}/{name}" if prefix else name

        if isinstance(value, dict):
            result.extend(find_files(value, extension, path))
        elif name.endswith(extension):
            result.append(path)

    return result


def folder_depth(tree):
    max_depth = 1

    for value in tree.values():
        if isinstance(value, dict):
            max_depth = max(max_depth, 1 + folder_depth(value))

    return max_depth

print("\n".join(tree_lines(TREE)))
print(total_size(TREE))
print(count_files(TREE))
print(find_files(TREE, ".py"))
print(find_files(TREE, ".md"))
print(folder_depth(TREE))
print(total_size(TREE["project"]["src"]))