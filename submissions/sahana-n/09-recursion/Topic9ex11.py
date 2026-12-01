def can_place(grid, row, col, value):
    # Check row
    for c in range(4):
        if grid[row][c] == value:
            return False

    # Check column
    for r in range(4):
        if grid[r][col] == value:
            return False

    # Check 2x2 box
    box_row = (row // 2) * 2
    box_col = (col // 2) * 2

    for r in range(box_row, box_row + 2):
        for c in range(box_col, box_col + 2):
            if grid[r][c] == value:
                return False

    return True


def is_valid_grid(grid):
    # Check rows
    for row in grid:
        seen = set()
        for value in row:
            if value != 0:
                if value in seen:
                    return False
                seen.add(value)

    # Check columns
    for col in range(4):
        seen = set()
        for row in range(4):
            value = grid[row][col]
            if value != 0:
                if value in seen:
                    return False
                seen.add(value)

    # Check boxes
    for box_row in range(0, 4, 2):
        for box_col in range(0, 4, 2):
            seen = set()

            for r in range(box_row, box_row + 2):
                for c in range(box_col, box_col + 2):
                    value = grid[r][c]

                    if value != 0:
                        if value in seen:
                            return False
                        seen.add(value)

    return True


def solve(grid):
    if not is_valid_grid(grid):
        return None

    board = [row[:] for row in grid]

    def backtrack():
        for row in range(4):
            for col in range(4):
                if board[row][col] == 0:

                    for value in range(1, 5):
                        if can_place(board, row, col, value):
                            board[row][col] = value

                            if backtrack():
                                return True

                            board[row][col] = 0

                    return False

        return True

    if backtrack():
        return board

    return None


def count_solutions(grid, limit=2):
    if not is_valid_grid(grid):
        return 0

    board = [row[:] for row in grid]
    count = 0

    def backtrack():
        nonlocal count

        if count >= limit:
            return

        for row in range(4):
            for col in range(4):
                if board[row][col] == 0:

                    for value in range(1, 5):
                        if can_place(board, row, col, value):
                            board[row][col] = value

                            backtrack()

                            board[row][col] = 0

                    return

        count += 1

    backtrack()
    return count


PUZZLE = [
    [1, 0, 0, 0],
    [0, 0, 3, 0],
    [0, 4, 0, 0],
    [0, 0, 0, 2],
]

solved = solve(PUZZLE)

for row in solved:
    print(" ".join(str(v) for v in row))

print(count_solutions(PUZZLE))
print(count_solutions([[0] * 4 for _ in range(4)], limit=5))
print(solve([[1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]))
print(PUZZLE[0])