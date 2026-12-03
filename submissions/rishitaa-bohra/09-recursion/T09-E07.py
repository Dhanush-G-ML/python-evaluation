
def subsets(items):
    items = list(items)

    if not items:
        return [[]]

    first = items[0]
    rest_subsets = subsets(items[1:])

    included = [[first] + subset for subset in rest_subsets]

    return rest_subsets + included


def combinations_of_size(items, k):
    items = list(items)

    if k == 0:
        return [[]]

    if k < 0 or k > len(items):
        return []

    if not items:
        return []

    first = items[0]

    included = [
        [first] + subset
        for subset in combinations_of_size(items[1:], k - 1)
    ]

    excluded = combinations_of_size(items[1:], k)

    return included + excluded


def subset_sum(items, target):
    items = list(items)

    if not items:
        if target == 0:
            return [[]]
        return []

    first = items[0]

    included = [
        [first] + subset
        for subset in subset_sum(items[1:], target - first)
    ]

    excluded = subset_sum(items[1:], target)

    return included + excluded


# Driver code
print(subsets([1, 2, 3]))
print(len(subsets(range(10))))
print(combinations_of_size(["a", "b", "c", "d"], 2))
print(subset_sum([3, 34, 4, 12, 5, 2], 9))
print(subset_sum([1, 2], 10))
