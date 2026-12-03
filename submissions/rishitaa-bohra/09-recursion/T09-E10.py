def solve_n_queens(n):
    solutions = []

    def backtrack(row, cols, diag1, diag2, current):
        if row == n:
            solutions.append(current[:])
            return

        for col in range(n):
            if (
                col in cols
                or (row - col) in diag1
                or (row + col) in diag2
            ):
                continue

            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            current.append(col)

            backtrack(row + 1, cols, diag1, diag2, current)

            current.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0, set(), set(), set(), [])
    return solutions


def format_board(solution):
    n = len(solution)
    rows = []

    for row, queen_col in enumerate(solution):
        line = []
        for col in range(n):
            line.append("Q" if col == queen_col else ".")
        rows.append("".join(line))

    return "\n".join(rows)


print(solve_n_queens(4))
print(format_board(solve_n_queens(4)[0]))
print([len(solve_n_queens(n)) for n in range(1, 9)])
print(solve_n_queens(3))
print(solve_n_queens(6)[0])