# CodSoft AI Internship — December 2026

**Intern:** Manoj Kumar K
**Domain:** Artificial Intelligence
**Batch:** DEC BATCH C39
**Duration:** 1–31 December 2026

This repository contains my solutions for the CodSoft AI Virtual Internship. I completed 3 of the 5 tasks, each in its own folder with its own README. Every task is written from scratch in pure Python — standard library only, no API keys, no paid services, nothing to install.

## Tasks

| # | Task | Folder | Run it |
|---|------|--------|--------|
| 1 | Rule-based chatbot | `chatbot/` | `python chatbot.py` |
| 2 | Tic-Tac-Toe AI (Minimax + Alpha-Beta Pruning) | `tic-tac-toe-ai/` | `python gui.py` (GUI) or `python tic_tac_toe.py` (terminal) |
| 3 | Content-based movie recommendation system | `movie-recommender/` | `python recommender.py "Inception"` |

## How to run (VS Code)

1. Clone or download this repository and open it in VS Code.
2. Open a terminal: **Terminal → New Terminal**.
3. Go into a task folder (`cd chatbot`, `cd tic-tac-toe-ai`, or `cd movie-recommender`) and run the command from the table above.

**Setup:** nothing to install. Every task uses only the Python standard library — no API keys, no paid services, no extra packages. Requires Python 3.8 or newer. (On Mac/Linux, use `python3` instead of `python`.)

Each task's README also notes a Google Colab backup option.

## 1. Rule-based chatbot — `chatbot/`

A friendly chatbot built from scratch in pure Python. It understands greetings (including time-aware "good morning"), remembers your name for the chat, makes small talk, tells the time and date, cracks jokes, and answers simple questions about AI, Python and the CodSoft internship — and gives a sensible reply when it doesn't understand. Run `python chatbot.py` and chat; type `bye` to exit.

## 2. Tic-Tac-Toe AI — `tic-tac-toe-ai/`

An unbeatable Tic-Tac-Toe AI using Minimax with Alpha-Beta Pruning — it never loses. Play Human vs AI in a clickable Tkinter window (`python gui.py`) or in the terminal (`python tic_tac_toe.py --mode human`), or watch two AIs play each other in demo mode (`python tic_tac_toe.py --mode ai`, or the "AI vs AI demo" button in the GUI).

## 3. Content-based movie recommendation system — `movie-recommender/`

Recommends movies similar to one you like, based on genres, keywords, and descriptions — using hand-written TF-IDF and cosine similarity over a built-in dataset of 67 movies (Hollywood, Bollywood and Kannada cinema). Every recommendation shows its similarity score **and the reason** — the genres and keywords it shares with your movie. Run `python recommender.py "Inception"` to get the top 5 similar movies.

## Repository structure

```
codsoft-ai-internship-dec-2026/
├── README.md
├── chatbot/
│   ├── chatbot.py
│   ├── README.md
│   └── requirements.txt
├── tic-tac-toe-ai/
│   ├── tic_tac_toe.py
│   ├── gui.py
│   ├── README.md
│   └── requirements.txt
└── movie-recommender/
    ├── recommender.py
    ├── movies.py
    ├── README.md
    └── requirements.txt
```

## 🎬 Demo video scripts (1 minute per task)

- **Chatbot:** run `python chatbot.py` → say hello → "my name is Manoj" → ask for the time, a joke, and "what is AI?" → ask "what is my name?" to show it remembers → type an unknown input to show the graceful fallback → `bye`.
- **Tic-Tac-Toe:** run `python gui.py` → play 2–3 moves as X → click **AI vs AI demo** and let a full game play out to a draw. One line to say: "The AI uses Minimax with Alpha-Beta Pruning, so it can never lose."
- **Movie recommender:** run `python recommender.py "Inception"` → show the top-5 list with reasons → run `python recommender.py "Kantara"` for a different cluster → run `python recommender.py "xyz"` to show the "Did you mean …?" handling.

## Submission

- Share this repository's link in the CodSoft submission form: https://forms.gle/kLiC7LuBtUbbCcCv6
- Post the demo video on LinkedIn with this repo's link, tagging @CODSOFT and using the hashtags #codsoft and #cip.
- Update your LinkedIn profile with the CodSoft internship.
