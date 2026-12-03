# Content-Based Movie Recommendation System

**CodSoft AI Internship — Task 3 | By Manoj Kumar K**

## ▶️ Run it (VS Code)

1. Open this folder in VS Code.
2. Open a terminal: **Terminal → New Terminal**.
3. Run:

```bash
python recommender.py "Inception"
```

That's it — no packages to install, no API keys, no setup. Requires Python 3.8 or newer. (On Mac/Linux, use `python3 recommender.py "Inception"` instead of `python`.) Run it without arguments (`python recommender.py`) for an interactive prompt.

> **Backup option — Google Colab:** upload `recommender.py` and `movies.py` to a Colab notebook and run `!python recommender.py "Inception"` in a cell. No changes needed.

Recommends movies similar to a movie you like, based on the movie's own
content — its genres, keywords and short description — rather than on
other users' ratings.

Every recommendation comes with a **reason**: the genres and keywords it
shares with the movie you picked, so you can see *why* it was recommended.

## How it works

Each movie is turned into a text document built from its genres (counted
three times, so sharing a genre matters most), keywords and description. Every
document is converted to a TF-IDF vector — words that are common across
many movies count for less, distinctive words count for more — and movies
are compared with cosine similarity. The 5 movies with the highest
similarity to the one you picked are returned, ranked by score (0 to 1,
where 1 means identical content), each with the genres and keywords it
shares with your movie.

## Dataset

67 well-known movies in `movies.py` (`MOVIES`), each with a title,
genre(s), keywords and a one-line description — Hollywood (*Inception*,
*Interstellar*, *The Dark Knight*, *The Godfather*), Bollywood (*3 Idiots*,
*Dangal*, *Lagaan*, *PK*) and Kannada cinema (*Kantara*, *777 Charlie*).

## How to run

No installation needed — pure Python standard library (Python 3.8+).

```bash
cd movie-recommender
python recommender.py "Inception"
```

Or run it without arguments for an interactive prompt:

```bash
python recommender.py
```

Type `list` to see all available movies, `quit` to exit. Matching is
case-insensitive and partial — `inception`, `dark knight` and `titanic`
all work. An unknown title prints a helpful "Did you mean …?" suggestion
and lists every movie.

## Example

Input:

```bash
python recommender.py "Inception"
```

Output:

```text
Because you liked 'Inception' (Sci-Fi, Action, Thriller), you may also like:

1. The Matrix — similarity 0.205
   Why: Shared genres: Sci-Fi, Action • keywords: reality
2. The Avengers — similarity 0.193
   Why: Shared genres: Sci-Fi, Action
3. Avengers: Endgame — similarity 0.191
   Why: Shared genres: Sci-Fi, Action
4. Terminator 2: Judgment Day — similarity 0.177
   Why: Shared genres: Sci-Fi, Action
5. Mad Max: Fury Road — similarity 0.177
   Why: Shared genres: Sci-Fi, Action
```

## 🎬 Demo video script (1 minute)

1. Run `python recommender.py "Inception"` and show the top-5 list with reasons.
2. Run `python recommender.py "Kantara"` to show a different cluster (Kannada cinema).
3. Run `python recommender.py "xyz"` to show the graceful "Did you mean …?" handling.

## Files

| File | What it is |
| --- | --- |
| `recommender.py` | Main program: TF-IDF + cosine similarity, CLI |
| `movies.py` | Built-in dataset of 67 movies |
| `requirements.txt` | No external dependencies (stdlib only) |
| `README.md` | This file |
```

## Project structure

- `recommender.py` — main program
- `movies.py` — dataset
- `README.md` — documentation
- `requirements.txt` — dependencies (none)
