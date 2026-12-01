def solve_n_queens(n):
    solutions = []
    queens = []  # queens[row] = column

    def backtrack(row):
        if row == n:
            solutions.append(queens[:])
            return

        for col in range(n):
            safe = True

            for prev_row in range(row):
                prev_col = queens[prev_row]

                if prev_col == col:
                    safe = False
                    break

                if abs(prev_col - col) == abs(prev_row - row):
                    safe = False
                    break

            if safe:
                queens.append(col)      # choose
                backtrack(row + 1)      # explore
                queens.pop()            # un-choose (backtrack)

    backtrack(0)
    return solutions


def format_board(solution):
    n = len(solution)
    rows = []

    for row in range(n):
        line = []

        for col in range(n):
            if col == solution[row]:
                line.append("Q")
            else:
                line.append(".")

        rows.append("".join(line))

    return "\n".join(rows)


print(solve_n_queens(4))
print(format_board(solve_n_queens(4)[0]))
print([len(solve_n_queens(n)) for n in range(1, 9)])
print(solve_n_queens(3))
print(solve_n_queens(6)[0])