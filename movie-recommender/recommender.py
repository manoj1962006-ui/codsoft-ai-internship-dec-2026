#!/usr/bin/env python3
"""
Content-Based Movie Recommendation System
CodSoft AI Internship — Task 3
By Manoj Kumar K

Recommends movies similar to a movie the user likes, based on content:
genre, keywords and short description. Pure Python standard library —
no external packages, no API keys, no paid services.

Method: each movie is turned into a text document (genres repeated so
they weigh more), converted to TF-IDF vectors, and compared with cosine
similarity. The 5 most similar movies (excluding the movie itself) are
returned, ranked by similarity score — and every recommendation comes
with a reason: the genres and keywords it shares with the movie you
picked, so you can see *why* it was recommended.

Usage:
    python3 recommender.py "Inception"
    python3 recommender.py            # interactive prompt
"""

import difflib
import math
import re
import sys
from collections import Counter

from movies import MOVIES

# Words too common to be useful for telling movies apart.
STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with",
    "his", "her", "its", "their", "he", "she", "it", "they", "is", "are",
    "was", "were", "be", "by", "at", "from", "as", "into", "who", "that",
    "after", "before", "when", "one", "last", "new", "young", "over",
}

TOP_N = 5


def tokenize(text):
    """Lowercase, split on non-letters/digits, drop stopwords."""
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [t for t in tokens if t not in STOPWORDS]


def movie_document(movie):
    """One text document per movie. Genres are repeated three times so that
    sharing a genre counts far more than sharing a single description word."""
    parts = []
    parts.extend(movie["genres"] * 3)
    parts.extend(movie["keywords"])
    parts.append(movie["description"])
    return " ".join(parts)


def build_tfidf(documents):
    """Return a list of vectors, one per document, as {term: tf-idf weight}.

    TF  = term count / total terms in the document.
    IDF = log(total docs / docs containing the term).
    """
    tokenized = [tokenize(doc) for doc in documents]
    n_docs = len(tokenized)

    doc_freq = Counter()
    for tokens in tokenized:
        for term in set(tokens):
            doc_freq[term] += 1

    idf = {term: math.log(n_docs / df) for term, df in doc_freq.items()}

    vectors = []
    for tokens in tokenized:
        counts = Counter(tokens)
        total = len(tokens) or 1
        vectors.append({term: (count / total) * idf[term]
                        for term, count in counts.items()})
    return vectors


def cosine_similarity(vec_a, vec_b):
    """Cosine similarity between two sparse {term: weight} vectors."""
    dot = sum(weight * vec_b.get(term, 0.0) for term, weight in vec_a.items())
    norm_a = math.sqrt(sum(w * w for w in vec_a.values()))
    norm_b = math.sqrt(sum(w * w for w in vec_b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def shared_content(movie_a, movie_b):
    """What two movies have in common: shared genres and shared keywords.

    This is the *reason* for a recommendation — shown next to each result.
    """
    genres = [g for g in movie_a["genres"] if g in movie_b["genres"]]
    keywords = [k for k in movie_a["keywords"] if k in movie_b["keywords"]]
    return genres, keywords


def find_movie(query):
    """Case-insensitive partial match. Returns (movie, other_matches).

    Exact title match wins; otherwise the shortest title containing the
    query wins, and any other partial matches are reported to the user.
    Returns (None, []) when nothing matches.
    """
    query = query.strip().lower()
    if not query:
        return None, []
    for movie in MOVIES:
        if movie["title"].lower() == query:
            return movie, []
    matches = [m for m in MOVIES if query in m["title"].lower()]
    if not matches:
        return None, []
    matches.sort(key=lambda m: len(m["title"]))
    return matches[0], matches[1:]


def suggest_titles(query, n=3):
    """Closest-matching titles for an unknown query ('Did you mean ...?')."""
    titles = [m["title"] for m in MOVIES]
    return difflib.get_close_matches(query.strip(), titles, n=n, cutoff=0.5)


def recommend(movie, vectors, top_n=TOP_N):
    """Top-N most similar movies to `movie`, as dicts with a reason.

    Each result has: title, score (0-1 cosine similarity), shared_genres
    and shared_keywords — the reason this movie was recommended.
    """
    index = MOVIES.index(movie)
    scored = []
    for i, other in enumerate(MOVIES):
        if i == index:
            continue
        score = cosine_similarity(vectors[index], vectors[i])
        genres, keywords = shared_content(movie, other)
        scored.append({
            "title": other["title"],
            "score": score,
            "shared_genres": genres,
            "shared_keywords": keywords,
        })
    scored.sort(key=lambda item: item["score"], reverse=True)
    return scored[:top_n]


def format_reason(rec):
    """One-line reason for a recommendation, e.g. 'Shared genres: Sci-Fi,
    Action • Shared keywords: reality'."""
    bits = []
    if rec["shared_genres"]:
        bits.append("genres: " + ", ".join(rec["shared_genres"]))
    if rec["shared_keywords"]:
        bits.append("keywords: " + ", ".join(rec["shared_keywords"]))
    if not bits:
        return "similar story and themes"
    return "Shared " + " • ".join(bits)


def list_movies():
    print(f"Available movies ({len(MOVIES)}):")
    for movie in MOVIES:
        print(f"  - {movie['title']} ({', '.join(movie['genres'])})")


def run(query):
    movie, others = find_movie(query)
    if movie is None:
        print(f"Sorry, I couldn't find a movie matching '{query}'.")
        suggestions = suggest_titles(query)
        if suggestions:
            print("Did you mean: " + ", ".join(f"'{s}'" for s in suggestions) + "?")
        print()
        list_movies()
        print("\nTip: try part of a title, e.g. 'inception' or 'dark knight'.")
        return

    if others:
        print(f"Found '{movie['title']}'. Other matches: "
              f"{', '.join(m['title'] for m in others)}")
        print()

    vectors = build_tfidf([movie_document(m) for m in MOVIES])
    recommendations = recommend(movie, vectors)

    print(f"Because you liked '{movie['title']}' "
          f"({', '.join(movie['genres'])}), you may also like:")
    print()
    for rank, rec in enumerate(recommendations, start=1):
        print(f"{rank}. {rec['title']} — similarity {rec['score']:.3f}")
        print(f"   Why: {format_reason(rec)}")


def main():
    if len(sys.argv) > 1:
        run(" ".join(sys.argv[1:]))
        return

    print("Content-Based Movie Recommender (CodSoft AI Internship — Task 3)")
    print(f"{len(MOVIES)} movies in the dataset. Type 'list' to see them, "
          "'quit' to exit.")
    while True:
        try:
            query = input("\nEnter a movie title: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if query.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            return
        if query.lower() == "list":
            list_movies()
            continue
        if not query:
            continue
        run(query)


if __name__ == "__main__":
    main()
