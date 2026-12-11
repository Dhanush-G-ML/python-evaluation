# T02-E10 - Challenge: tic-tac-toe referee
#
# Read moves from standard input, one cell number (1 to 9) per line; `X` plays first and the players alternate. Cells are numbered left to right, top to bottom. Write `winner(board)` (returns `"X"`, `"O"` or `None`; the board is a list of 9 single characters with `" "` for empty), `render(board)` and `play(moves)` which returns `(board, result, messages)`.
#
# - Invalid moves do not change the board or the current player and add one message: `Invalid move <m>: not a number`, `Invalid move <m>: must be 1-9` or `Invalid move <m>: cell taken`.
# - Stop processing moves once someone has won or the board is full.
# - Result is `X wins`, `O wins`, `Draw` or `Game in progress`.
#
# Print the messages, then the board (empty cells show their number), then the result. Board layout is shown in the expected output.

import sys


_WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def winner(board):
    for first, second, third in _WINNING_LINES:
        if board[first] != " " and board[first] == board[second] == board[third]:
            return board[first]
    return None


def render(board):
    rows = []
    for row_index in range(3):
        cells = []
        for column_index in range(3):
            index = row_index * 3 + column_index
            cells.append(board[index] if board[index] != " " else str(index + 1))
        rows.append(" " + " | ".join(cells))
    return "\n---+---+---\n".join(rows)


def play(moves):
    board = [" "] * 9
    player = "X"
    messages = []

    for move in moves:
        if winner(board) is not None or " " not in board:
            break

        move_text = str(move)
        try:
            cell = int(move_text)
        except ValueError:
            messages.append(f"Invalid move {move_text}: not a number")
            continue

        if not 1 <= cell <= 9:
            messages.append(f"Invalid move {move_text}: must be 1-9")
            continue
        if board[cell - 1] != " ":
            messages.append(f"Invalid move {move_text}: cell taken")
            continue

        board[cell - 1] = player
        if winner(board) is not None or " " not in board:
            break
        player = "O" if player == "X" else "X"

    winning_player = winner(board)
    if winning_player is not None:
        result = f"{winning_player} wins"
    elif " " not in board:
        result = "Draw"
    else:
        result = "Game in progress"

    return board, result, messages


def main():
    moves = [line.rstrip("\r\n") for line in sys.stdin]
    board, result, messages = play(moves)

    for message in messages:
        print(message)
    print(render(board))
    print(result)


if __name__ == "__main__":
    main()
