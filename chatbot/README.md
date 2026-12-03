# Rule-Based Chatbot — CodSoft AI Internship (Task 1)

## ▶️ Run it (VS Code)

1. Open this folder in VS Code.
2. Open a terminal: **Terminal → New Terminal**.
3. Run:

```bash
python chatbot.py
```

That's it — no packages to install, no API keys, no setup. Requires Python 3.8 or newer. (On Mac/Linux, use `python3 chatbot.py` instead of `python`.)

> **Backup option — Google Colab:** upload `chatbot.py` to a Colab notebook and run `!python chatbot.py` in a cell. No changes needed.

A simple rule-based chatbot built from scratch in pure Python by **Manoj Kumar K**
for the CodSoft AI Internship (December 2026, Batch DEC BATCH C39).

## What it does

CocoBot chats with you in the terminal. It matches what you type against a set
of regex/keyword rules and replies with a randomly chosen response, so the same
question doesn't always get the same canned answer.

It can handle:

- **Greetings** — hello, hi, hey, namaste, good morning / afternoon / evening (time-aware)
- **Your name** — "my name is ..." and it remembers it for the whole chat; ask "what's my name?"
- **Small talk** — "how are you?", "what's up?", "I'm good", "I'm bored", "I'm sad"
- **Its name** — "what's your name?", "who are you?", "tell me about yourself"
- **Who built it** — "who made you?", "who is Manoj?"
- **What it can do** — "what can you do?", "help"
- **Time and date** — "what time is it?", "what's the date today?"
- **Jokes** — "tell me a joke" (10 jokes included)
- **Favourites** — "what's your favourite colour / food / movie?"
- **Questions** — "what is AI?", "what is machine learning?", "what is Python?", "how old are you?", "where are you from?"
- **CodSoft** — "what is CodSoft?", "tell me about the internship"
- **Fun** — "I love you", "sing a song", "meaning of life"
- **Thanks** — "thank you", "thanks"
- **Goodbye / exit** — bye, goodbye, exit, quit
- **Unknown input** — a sensible fallback reply asking you to rephrase

## How it works

- `chatbot.py` holds a list of rules: each rule is a regex pattern paired with
  several possible replies.
- `get_response()` checks the user's input against the rules in order and
  returns a random matching reply (filling in the real time/date where needed).
- A `SESSION` dictionary remembers the user's name for the chat: say
  "my name is Manoj" once, and the bot greets you by name after that.
- If nothing matches, it returns a random fallback reply.
- Only the Python standard library is used (`re`, `random`, `datetime`) —
  no APIs, no API keys, no external packages.

## How to run

```bash
python chatbot.py
```

Requires Python 3.8 or newer. No packages to install.

## Example conversation

```
=======================================================
  CocoBot — Rule-Based Chatbot  (CodSoft AI Internship)
  Built by Manoj Kumar K in pure Python
  Type 'bye' to exit.
=======================================================

You: hello
CocoBot: Hi there! What can I do for you?

You: my name is Manoj
CocoBot: Nice to meet you, Manoj! I'll remember your name.

You: what's your name?
CocoBot: I'm CocoBot — a simple rule-based chatbot built in Python!

You: what time is it?
CocoBot: It's 09:24 PM right now.

You: tell me a joke
CocoBot: Why don't programmers like nature? It has too many bugs!

You: what is my name?
CocoBot: Your name is Manoj — I remembered it!

You: thank you
CocoBot: You're welcome, Manoj! Anything else I can help with?

You: blah blah random words
CocoBot: Hmm, I'm not sure I understand. Could you rephrase that?

You: bye
CocoBot: Goodbye, Manoj! It was nice chatting with you. Have a great day!
```

## 🎬 Demo video script (1 minute)

1. Run `python chatbot.py`, say hello, then "my name is Manoj".
2. Ask "what time is it?", "tell me a joke", and "what is AI?".
3. Ask "what is my name?" — show the bot remembering it.
4. Type an unknown input ("blah blah") to show the graceful fallback, then `bye`.

## Files

| File | Description |
| --- | --- |
| `chatbot.py` | The chatbot program (run this) |
| `README.md` | This file |
| `requirements.txt` | Dependencies (standard library only — nothing to install) |
