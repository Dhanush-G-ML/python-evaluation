def flatten(nested):
    result = []

    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result


def max_depth(nested):
    if not nested:
        return 1

    deepest = 0

    for item in nested:
        if isinstance(item, list):
            deepest = max(deepest, max_depth(item))

    return deepest + 1


def deep_sum(nested):
    total = 0

    for item in nested:
        if isinstance(item, list):
            total += deep_sum(item)
        else:
            total += item

    return total


data = [1, [2, [3, [4]], 5], [], [[6]]]

print(flatten(data))
print(max_depth(data), max_depth([1, 2, 3]), max_depth([]))
print(deep_sum(data))
print(flatten(["ab", ["cd", ["ef"]]]))
print(data)