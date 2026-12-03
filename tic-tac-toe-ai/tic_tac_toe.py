"""
Tic-Tac-Toe AI with Minimax and Alpha-Beta Pruning
===================================================
CodSoft AI Internship — Task 2
Author: Manoj Kumar K
Batch: DEC BATCH C39 (1–31 Dec 2026)

An unbeatable Tic-Tac-Toe AI. The AI explores every possible move with
the Minimax algorithm and prunes branches that cannot change the result
with Alpha-Beta Pruning, so it never loses: it wins whenever the human
makes a mistake and draws otherwise.

Pure Python, standard library only — no external packages, no APIs.

Modes:
  1. Human vs AI  — play in the terminal (choose X or O).
  2. AI vs AI     — a full game played automatically (demo mode).

Run:
  python tic_tac_toe.py                  # interactive menu
  python tic_tac_toe.py --mode human     # Human vs AI (asks X or O)
  python tic_tac_toe.py --mode human --human O
  python tic_tac_toe.py --mode ai        # AI vs AI demo
"""

import argparse
import sys
import time

# All winning lines on a 3x3 board (cells numbered 0-8, shown as 1-9).
WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
)

EMPTY = " "

# Preferred move order for tie-breaking: centre, then corners, then edges.
# Minimax alone already guarantees never losing; this order just makes the
# AI pick the strongest-looking move among equally good ones.
MOVE_ORDER = (4, 0, 2, 6, 8, 1, 3, 5, 7)


def new_board():
    """Return a fresh, empty board (a list of 9 cells)."""
    return [EMPTY] * 9


def print_board(board):
    """Print the board in a clean, readable layout (positions 1-9)."""
    def cell(i):
        return board[i] if board[i] != EMPTY else str(i + 1)

    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()


def winner(board):
    """Return 'X' or 'O' if that player has won, else None."""
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_full(board):
    """Return True when no empty cells remain."""
    return EMPTY not in board


def is_draw(board):
    """Return True when the board is full with no winner."""
    return is_full(board) and winner(board) is None


def available_moves(board):
    """Return empty cells in preferred (centre, corners, edges) order."""
    return [i for i in MOVE_ORDER if board[i] == EMPTY]


def other_player(player):
    return "O" if player == "X" else "X"


def minimax(board, depth, is_maximizing, ai, human, alpha, beta):
    """Minimax with Alpha-Beta Pruning.

    Returns the best achievable score from `ai`'s point of view:
      win  = 10 - depth   (faster wins score higher)
      loss = depth - 10   (slower losses score higher)
      draw = 0

    `alpha` is the best score the maximiser (AI) is already guaranteed;
    `beta` is the best score the minimiser (opponent) is already
    guaranteed. When beta <= alpha the branch cannot affect the result,
    so it is pruned — skipped without being explored.
    """
    result = winner(board)
    if result == ai:
        return 10 - depth
    if result == human:
        return depth - 10
    if is_full(board):
        return 0

    if is_maximizing:
        best = -float("inf")
        for move in available_moves(board):
            board[move] = ai
            score = minimax(board, depth + 1, False, ai, human, alpha, beta)
            board[move] = EMPTY
            best = max(best, score)
            alpha = max(alpha, best)
            if beta <= alpha:  # prune: opponent would never allow this
                break
        return best

    best = float("inf")
    for move in available_moves(board):
        board[move] = human
        score = minimax(board, depth + 1, True, ai, human, alpha, beta)
        board[move] = EMPTY
        best = min(best, score)
        beta = min(beta, best)
        if beta <= alpha:  # prune: AI would never allow this
            break
    return best


def best_move(board, ai, human):
    """Return the AI's best move (cell index 0-8) using Minimax + pruning."""
    best_score = -float("inf")
    move = None
    for candidate in available_moves(board):
        board[candidate] = ai
        score = minimax(board, 1, False, ai, human,
                        -float("inf"), float("inf"))
        board[candidate] = EMPTY
        if score > best_score:
            best_score = score
            move = candidate
    return move


def parse_human_move(raw, board):
    """Validate a human move. Return (cell index, error message or None).

    Accepts positions 1-9. Rejects non-numbers, out-of-range input and
    occupied cells — the caller re-prompts on any error.
    """
    try:
        pos = int(str(raw).strip())
    except (TypeError, ValueError):
        return None, "Please enter a number from 1 to 9."
    if pos < 1 or pos > 9:
        return None, "That number is out of range — enter a number from 1 to 9."
    if board[pos - 1] != EMPTY:
        return None, f"Cell {pos} is already taken — pick an empty cell."
    return pos - 1, None


def get_human_move(board, human):
    """Prompt until the human enters a valid move; return the cell index."""
    while True:
        try:
            raw = input(f"Your move ({human}) — enter a number 1-9: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGame quit. Thanks for playing!")
            sys.exit(0)
        move, error = parse_human_move(raw, board)
        if error:
            print(f"Invalid move: {error}")
            continue
        return move


def announce_result(board):
    """Print the final result and return 'X', 'O', 'draw', or None."""
    win = winner(board)
    if win:
        print(f"{win} wins!")
        return win
    if is_draw(board):
        print("It's a draw!")
        return "draw"
    return None


def play_human_vs_ai(human="X"):
    """Mode 1: Human vs AI in the terminal. Returns the result."""
    human = human.upper()
    if human not in ("X", "O"):
        print("Invalid choice — human must be X or O.")
        return None
    ai = other_player(human)

    print(f"\nYou are {human}, the AI is {ai}.")
    print("Enter a number 1-9 to place your mark (positions match the board).")
    board = new_board()
    print_board(board)
    turn = "X"  # X always moves first

    while True:
        if turn == human:
            move = get_human_move(board, human)
            board[move] = human
            print(f"\nYou played {human} at position {move + 1}.")
        else:
            move = best_move(board, ai, human)
            board[move] = ai
            print(f"\nAI ({ai}) plays at position {move + 1}.")
        print_board(board)

        result = announce_result(board)
        if result:
            return result
        turn = other_player(turn)


def play_ai_vs_ai(delay=0.7, verbose=True):
    """Mode 2: AI vs AI demo — a full game played automatically.

    Two optimal players always draw, so this should end in a draw.
    Returns the result ('X', 'O' or 'draw').
    """
    board = new_board()
    turn = "X"
    if verbose:
        print("\nAI vs AI demo — X (AI) vs O (AI). Two optimal players draw.")
        print_board(board)
    while True:
        ai, human = turn, other_player(turn)
        move = best_move(board, ai, human)
        board[move] = ai
        if verbose:
            print(f"AI ({ai}) plays at position {move + 1}.")
            print_board(board)
        if delay:
            time.sleep(delay)
        result = announce_result(board)
        if result:
            return result
        turn = other_player(turn)


def choose_mode():
    """Interactive menu shown when no --mode flag is given."""
    print("\n=== Tic-Tac-Toe AI (Minimax + Alpha-Beta Pruning) ===")
    print("1. Human vs AI")
    print("2. AI vs AI demo")
    while True:
        try:
            choice = input("Choose a mode (1 or 2): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if choice == "1":
            while True:
                try:
                    human = input("Play as X or O? (X goes first) [X]: ").strip().upper() or "X"
                except (EOFError, KeyboardInterrupt):
                    print("\nGoodbye!")
                    return
                if human in ("X", "O"):
                    break
                print("Please enter X or O.")
            play_human_vs_ai(human)
            return
        if choice == "2":
            play_ai_vs_ai()
            return
        print("Please enter 1 or 2.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Unbeatable Tic-Tac-Toe AI (Minimax + Alpha-Beta Pruning).")
    parser.add_argument("--mode", choices=["human", "ai"], default=None,
                        help="'human' = Human vs AI, 'ai' = AI vs AI demo")
    parser.add_argument("--human", default="X",
                        help="human's mark in Human vs AI mode: X or O (default: X)")
    parser.add_argument("--delay", type=float, default=0.7,
                        help="seconds between moves in AI vs AI demo (default: 0.7, use 0 for instant)")
    args = parser.parse_args(argv)

    if args.mode == "human":
        play_human_vs_ai(args.human)
    elif args.mode == "ai":
        play_ai_vs_ai(delay=args.delay)
    else:
        choose_mode()


if __name__ == "__main__":
    main()
