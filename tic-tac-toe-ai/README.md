# Tic-Tac-Toe AI — Minimax with Alpha-Beta Pruning

**CodSoft AI Internship — Task 2 | Manoj Kumar K | Batch DEC BATCH C39 (Dec 2026)**

## ▶️ Run it (VS Code)

1. Open this folder in VS Code.
2. Open a terminal: **Terminal → New Terminal**.
3. Run:

```bash
python tic_tac_toe.py
```

That's it — no packages to install, no API keys, no setup. Requires Python 3.8 or newer. (On Mac/Linux, use `python3 tic_tac_toe.py` instead of `python`.) The menu lets you pick Human vs AI or the AI vs AI demo.

## 🖥️ Graphical version (best for the demo video)

Prefer clicking to typing? Run the Tkinter GUI — same unbeatable AI, in a window:

```bash
python gui.py
```

Click a square to play, choose X or O at the top, watch the score, or press **AI vs AI demo** to watch two perfect players draw a full game on their own. (Needs a graphical display; the terminal version above works anywhere.)

> **Backup option — Google Colab:** upload `tic_tac_toe.py` to a Colab notebook and run `!python tic_tac_toe.py --mode ai --delay 0` in a cell. No changes needed. (The GUI needs a display, so it does not run in Colab.)

An unbeatable Tic-Tac-Toe AI in pure Python. Play against it in the terminal, click through it in a graphical window, or watch two AIs play each other in demo mode.

## What it does

- **Human vs AI (terminal)** — you pick X or O and play in the command line. The board is printed after every move, and invalid moves (occupied cells, out-of-range or non-numeric input) are rejected with a clear message and you are asked again.
- **Human vs AI (GUI)** — `python gui.py` opens a clickable 3×3 board with a score tracker, X/O choice, and a New Game button.
- **AI vs AI demo** — a full game plays automatically, move by move, in the terminal (`--mode ai`) or in the GUI ("AI vs AI demo" button). Useful for the demo video.
- **Win / draw detection** — the game announces the winner or a draw as soon as it happens and stops.

## How Minimax + Alpha-Beta Pruning works

Minimax explores every possible future move: it assumes the AI always picks the move that maximises its score (win = +10, draw = 0, loss = −10, with faster wins preferred) while the opponent always picks the move that minimises it, so the AI chooses the move with the best guaranteed outcome. Alpha-Beta Pruning speeds this up by skipping branches that cannot change the result — once a line is proven worse than an option already found, it is cut off without being explored. Because Tic-Tac-Toe is small enough to search completely, this AI can never lose: it wins whenever the opponent makes a mistake and draws otherwise.

## How to run

No installation needed — Python 3 only, standard library only (see `requirements.txt`).

```bash
cd tic-tac-toe-ai

# Interactive menu (choose Human vs AI or AI vs AI)
python tic_tac_toe.py

# Mode 1: Human vs AI (you are X, X goes first)
python tic_tac_toe.py --mode human

# Mode 1, playing as O (the AI goes first)
python tic_tac_toe.py --mode human --human O

# Mode 2: AI vs AI demo
python tic_tac_toe.py --mode ai

# AI vs AI demo, instant (no pause between moves)
python tic_tac_toe.py --mode ai --delay 0
```

Board positions are numbered 1–9, left to right, top to bottom:

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

## Files

| File | Purpose |
| --- | --- |
| `tic_tac_toe.py` | The whole game: board, Minimax + Alpha-Beta AI, both modes, move validation |
| `gui.py` | Tkinter graphical version — same AI engine, clickable board |
| `README.md` | This file |
| `requirements.txt` | Dependencies (none — standard library only) |

## 🎬 Demo video script (1 minute)

1. Run `python gui.py` and play 2–3 moves as X — show the AI answering instantly.
2. Click **AI vs AI demo** and let a full game play out to a draw.
3. Say one line: "The AI uses Minimax with Alpha-Beta Pruning, so it can never lose."
