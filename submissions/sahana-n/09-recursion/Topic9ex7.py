def subsets(items):
    items = list(items)

    if not items:
        return [[]]

    first = items[0]
    rest_subsets = subsets(items[1:])

    with_first = [[first] + subset for subset in rest_subsets]

    return rest_subsets + with_first


def combinations_of_size(items, k):
    items = list(items)

    if k == 0:
        return [[]]

    if not items:
        return []

    first = items[0]
    rest = items[1:]

    include_first = [
        [first] + combo
        for combo in combinations_of_size(rest, k - 1)
    ]

    exclude_first = combinations_of_size(rest, k)

    return include_first + exclude_first


def subset_sum(items, target):
    items = list(items)

    if not items:
        if target == 0:
            return [[]]
        return []

    first = items[0]
    rest = items[1:]

    include_first = [
        [first] + subset
        for subset in subset_sum(rest, target - first)
    ]

    exclude_first = subset_sum(rest, target)

    return include_first + exclude_first


print(subsets([1, 2, 3]))
print(len(subsets(range(10))))
print(combinations_of_size(["a", "b", "c", "d"], 2))
print(subset_sum([3, 34, 4, 12, 5, 2], 9))
print(subset_sum([1, 2], 10))