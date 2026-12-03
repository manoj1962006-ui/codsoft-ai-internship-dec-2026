"""
Tic-Tac-Toe AI — Tkinter GUI
============================
CodSoft AI Internship — Task 2 (December 2026)
Author: Manoj Kumar K | Batch: DEC BATCH C39

A graphical front-end for the same unbeatable Minimax + Alpha-Beta
Pruning engine in tic_tac_toe.py. Click a square to play; the AI
answers instantly. Also includes an AI vs AI demo button that plays
a full game on its own.

Pure Python, standard library only (tkinter is bundled with Python).
No packages to install, no API keys.

Run it with:
    python gui.py

(Requires a graphical display. The command-line game in
tic_tac_toe.py works anywhere, including without a display.)
"""

import tkinter as tk

from tic_tac_toe import (
    EMPTY,
    best_move,
    is_draw,
    new_board,
    other_player,
    winner,
)

FONT_BIG = ("Arial", 36, "bold")
FONT_STATUS = ("Arial", 13)
FONT_SMALL = ("Arial", 11)

# Colours for X and O so the board is easy to read in the demo video.
COLOUR_X = "#1a73e8"   # blue
COLOUR_O = "#d93025"   # red


class TicTacToeGUI:
    """The game window. All game logic lives in tic_tac_toe.py."""

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe AI — Minimax + Alpha-Beta Pruning")
        self.root.resizable(False, False)

        self.human = "X"      # the human's mark (X goes first)
        self.ai = "O"
        self.board = new_board()
        self.game_over = False
        self.demo_running = False
        self.score = {"You": 0, "AI": 0, "Draws": 0}

        # --- Top bar: who plays what, and the score. ---
        top = tk.Frame(root, padx=10, pady=8)
        top.pack(fill="x")

        tk.Label(top, text="Play as:", font=FONT_SMALL).pack(side="left")
        self.mark_var = tk.StringVar(value="X")
        for mark in ("X", "O"):
            tk.Radiobutton(top, text=mark, variable=self.mark_var,
                           value=mark, font=FONT_SMALL,
                           command=self._on_mark_change).pack(side="left")
        self.score_label = tk.Label(top, text=self._score_text(),
                                    font=FONT_SMALL)
        self.score_label.pack(side="right")

        # --- The 3x3 board. ---
        board_frame = tk.Frame(root, padx=10, pady=5)
        board_frame.pack()
        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                board_frame, text=" ", font=FONT_BIG, width=3, height=1,
                command=lambda idx=i: self.on_click(idx))
            btn.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.buttons.append(btn)

        # --- Status line. ---
        self.status = tk.Label(root, text="Your turn (X) — click a square!",
                               font=FONT_STATUS, pady=8)
        self.status.pack()

        # --- Bottom buttons. ---
        bottom = tk.Frame(root, padx=10, pady=8)
        bottom.pack(fill="x")
        tk.Button(bottom, text="New Game", font=FONT_SMALL,
                  command=self.new_game).pack(side="left", padx=4)
        tk.Button(bottom, text="AI vs AI demo", font=FONT_SMALL,
                  command=self.start_demo).pack(side="left", padx=4)
        tk.Button(bottom, text="Quit", font=FONT_SMALL,
                  command=root.destroy).pack(side="right", padx=4)

    # -- helpers ---------------------------------------------------------
    def _score_text(self):
        return (f"You {self.score['You']}  •  "
                f"AI {self.score['AI']}  •  "
                f"Draws {self.score['Draws']}")

    def _set_status(self, text):
        self.status.config(text=text)

    def _refresh_board(self):
        for i, btn in enumerate(self.buttons):
            mark = self.board[i]
            btn.config(text=mark if mark != EMPTY else " ",
                       fg=COLOUR_X if mark == "X" else COLOUR_O,
                       state="disabled" if (self.game_over or mark != EMPTY)
                       else "normal")

    def _finish(self, result):
        """Record the result, update the score and announce it."""
        self.game_over = True
        if result == "draw":
            self.score["Draws"] += 1
            text = "It's a draw! The AI cannot be beaten."
        elif result == self.human and not self.demo_running:
            self.score["You"] += 1
            text = "You win! (That should not happen against this AI…)"
        elif self.demo_running:
            # AI vs AI demo: no human is playing, so no score is credited.
            text = f"Demo over — {result} wins!"
        else:
            self.score["AI"] += 1
            text = "AI wins! Better luck next time."
        self.score_label.config(text=self._score_text())
        self._set_status(text)
        self._refresh_board()
        # No pop-up: the result stays visible in the status line and the
        # score, so a demo video (or an automated run) never waits on a
        # click to continue.

    def _check_end(self):
        """Return True if the game just ended (win or draw)."""
        win = winner(self.board)
        if win:
            self._finish(win)
            return True
        if is_draw(self.board):
            self._finish("draw")
            return True
        return False

    # -- moves -----------------------------------------------------------
    def on_click(self, idx):
        """Human clicks a square."""
        if self.game_over or self.demo_running:
            return
        if self.board[idx] != EMPTY:
            return
        self.board[idx] = self.human
        self._refresh_board()
        if self._check_end():
            return
        self._set_status(f"AI ({self.ai}) is thinking…")
        # Let the window redraw before the AI computes its move.
        self.root.after(350, self._ai_move)

    def _ai_move(self):
        """AI takes its turn (used after a human move and in demo mode)."""
        if self.game_over:
            return
        move = best_move(self.board, self.ai, self.human)
        if move is None:  # board full — should not happen, but be safe
            self._check_end()
            return
        self.board[move] = self.ai
        self._refresh_board()
        if self._check_end():
            return
        self._set_status(f"Your turn ({self.human}) — click a square!")

    # -- controls --------------------------------------------------------
    def _on_mark_change(self):
        """Human switched between X and O — restart with the new mark."""
        self.human = self.mark_var.get()
        self.ai = other_player(self.human)
        self.new_game()

    def new_game(self):
        """Reset the board for a new game."""
        self.demo_running = False
        self.game_over = False
        self.board = new_board()
        self._refresh_board()
        if self.human == "O":
            # AI (X) moves first.
            self._set_status("AI (X) moves first…")
            self.root.after(350, self._ai_move)
        else:
            self._set_status("Your turn (X) — click a square!")

    def start_demo(self):
        """AI vs AI: two optimal players play a full game by themselves."""
        self.new_game()
        self.demo_running = True
        self._set_status("AI vs AI demo — two perfect players (expect a draw)…")
        self.root.after(500, self._demo_step)

    def _demo_step(self):
        """One move of the AI vs AI demo. The two AIs take turns."""
        if self.game_over:
            self.demo_running = False
            return
        # Whose turn is it? X moves first; count the marks on the board.
        played = sum(1 for cell in self.board if cell != EMPTY)
        turn = "X" if played % 2 == 0 else "O"
        opponent = other_player(turn)
        move = best_move(self.board, turn, opponent)
        if move is None:
            self._check_end()
            self.demo_running = False
            return
        self.board[move] = turn
        self._refresh_board()
        if self._check_end():
            self.demo_running = False
            return
        self._set_status(f"Demo: {turn} played square {move + 1}…")
        self.root.after(600, self._demo_step)


def main():
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
