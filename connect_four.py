"""Connect Four against a computer player that uses minimax with alpha-beta pruning."""
from __future__ import annotations

import argparse
import math

ROWS, COLS = 6, 7
EMPTY, HUMAN, AI = ".", "X", "O"

# Every line of 4 cells on the board: horizontal, vertical and both diagonals (69 in total).
WINDOWS: list[tuple[tuple[int, int], ...]] = []
for r in range(ROWS):
    for c in range(COLS):
        for dr, dc in ((0, 1), (1, 0), (1, 1), (-1, 1)):
            cells = tuple((r + dr * i, c + dc * i) for i in range(4))
            if all(0 <= rr < ROWS and 0 <= cc < COLS for rr, cc in cells):
                WINDOWS.append(cells)

# Try the middle columns first: they are usually the strongest moves, so pruning cuts more.
MOVE_ORDER = sorted(range(COLS), key=lambda c: abs(c - COLS // 2))

Board = list[list[str]]


def new_board() -> Board:
    return [[EMPTY] * COLS for _ in range(ROWS)]


def valid_moves(board: Board) -> list[int]:
    return [c for c in MOVE_ORDER if board[0][c] == EMPTY]


def drop(board: Board, col: int, piece: str) -> int:
    """Drop a piece into a column and return the row it lands in."""
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            board[row][col] = piece
            return row
    raise ValueError(f"column {col + 1} is full")


def winner(board: Board) -> str | None:
    for cells in WINDOWS:
        first = board[cells[0][0]][cells[0][1]]
        if first != EMPTY and all(board[r][c] == first for r, c in cells[1:]):
            return first
    return None


def score_window(pieces: list[str], me: str, opponent: str) -> int:
    mine, theirs, empty = pieces.count(me), pieces.count(opponent), pieces.count(EMPTY)
    if mine == 3 and empty == 1:
        return 5
    if mine == 2 and empty == 2:
        return 2
    if theirs == 3 and empty == 1:
        return -4
    return 0


def evaluate(board: Board, me: str = AI, opponent: str = HUMAN) -> int:
    """Heuristic score for positions that are not finished yet."""
    score = 3 * sum(1 for r in range(ROWS) if board[r][COLS // 2] == me)
    for cells in WINDOWS:
        score += score_window([board[r][c] for r, c in cells], me, opponent)
    return score


def minimax(board: Board, depth: int, alpha: float, beta: float, maximizing: bool) -> tuple[float, int | None]:
    won = winner(board)
    if won == AI:
        return 1_000_000 + depth, None  # a quicker win scores higher
    if won == HUMAN:
        return -1_000_000 - depth, None
    moves = valid_moves(board)
    if not moves:
        return 0, None
    if depth == 0:
        return evaluate(board), None

    best_move = moves[0]
    if maximizing:
        best = -math.inf
        for col in moves:
            row = drop(board, col, AI)
            score, _ = minimax(board, depth - 1, alpha, beta, False)
            board[row][col] = EMPTY
            if score > best:
                best, best_move = score, col
            alpha = max(alpha, best)
            if alpha >= beta:
                break
    else:
        best = math.inf
        for col in moves:
            row = drop(board, col, HUMAN)
            score, _ = minimax(board, depth - 1, alpha, beta, True)
            board[row][col] = EMPTY
            if score < best:
                best, best_move = score, col
            beta = min(beta, best)
            if alpha >= beta:
                break
    return best, best_move


def best_move(board: Board, depth: int = 5) -> int:
    _, col = minimax(board, depth, -math.inf, math.inf, True)
    assert col is not None
    return col


def render(board: Board) -> str:
    lines = [" ".join(str(c + 1) for c in range(COLS))]
    lines += [" ".join(row) for row in board]
    lines.append("-" * (COLS * 2 - 1))
    return "\n".join(lines)


def ask_column(board: Board) -> int:
    while True:
        text = input(f"Your move (1-{COLS}): ").strip()
        if text.isdigit() and 1 <= int(text) <= COLS:
            col = int(text) - 1
            if board[0][col] == EMPTY:
                return col
            print("That column is full.")
        else:
            print(f"Please type a number from 1 to {COLS}.")


def play(depth: int) -> None:
    board = new_board()
    human_turn = input("Do you want to go first? (y/n): ").strip().lower() != "n"
    print(f"\nYou are {HUMAN}, the computer is {AI}. Connect four in a row to win.\n")
    while True:
        print(render(board) + "\n")
        if human_turn:
            drop(board, ask_column(board), HUMAN)
        else:
            col = best_move(board, depth)
            drop(board, col, AI)
            print(f"Computer plays column {col + 1}")
        won = winner(board)
        if won or not valid_moves(board):
            print("\n" + render(board) + "\n")
            print({HUMAN: "You win! 🎉", AI: "The computer wins."}.get(won, "It's a draw."))
            return
        human_turn = not human_turn


def main() -> None:
    parser = argparse.ArgumentParser(description="Play Connect Four against a minimax AI.")
    parser.add_argument("--depth", type=int, default=5, choices=range(1, 9), metavar="1-8",
                        help="how many moves ahead the AI looks (default: 5)")
    args = parser.parse_args()
    play(args.depth)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
