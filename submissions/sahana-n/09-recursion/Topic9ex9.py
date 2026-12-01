def permutations(items):
    items = list(items)

    if not items:
        return [[]]

    result = []

    for i in range(len(items)):
        first = items[i]
        remaining = items[:i] + items[i + 1:]

        for perm in permutations(remaining):
            result.append([first] + perm)

    return result


def unique_permutations(text):
    if text == "":
        return [""]

    result = []
    seen = set()

    for i in range(len(text)):
        ch = text[i]

        if ch in seen:
            continue

        seen.add(ch)

        remaining = text[:i] + text[i + 1:]

        for perm in unique_permutations(remaining):
            result.append(ch + perm)

    return result


def permutation_count(n):
    if n <= 1:
        return 1

    return n * permutation_count(n - 1)


print(permutations([1, 2, 3]))
print(len(permutations(range(5))), permutation_count(5))
print(["".join(p) for p in permutations("abc")][:3])
print(unique_permutations("aab"))
print(len(permutations("aab")), len(unique_permutations("aab")))
print(permutations([]))