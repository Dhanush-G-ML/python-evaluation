def even_squares(nums):
    return [n * n for n in nums if n % 2 == 0]


def word_lengths(words):
    return {word: len(word) for word in words}


def first_letters(words):
    return {word[0] for word in words}


def flatten(matrix):
    return [x for row in matrix for x in row]


def transpose(matrix):
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]


def main():
    print(even_squares(range(1, 11)))

    print(word_lengths(["apple", "kiwi", "banana", "fig"]))

    print(sorted(first_letters(
        ["apple", "avocado", "banana", "blueberry", "cherry"]
    )))

    print(flatten([[1, 2, 3], [4, 5, 6]]))

    print(transpose([[1, 2, 3], [4, 5, 6]]))


if __name__ == "__main__":
    main()