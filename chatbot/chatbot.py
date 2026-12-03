# -----------------------------------------------------------------------------
# Rule-Based Chatbot
# CodSoft AI Internship — Task 1 (December 2026)
# Author: Manoj Kumar K
#
# A rule-based chatbot built from scratch in pure Python.
# It matches user input against regex patterns and keyword rules, then
# replies with a randomly chosen response from a matching set — so the
# same question does not always get the same canned answer.
#
# It also remembers the user's name for the session ("my name is ..."),
# answers time-aware greetings, and gives a sensible fallback when it
# does not understand something.
#
# Only the Python standard library is used (re, random, datetime).
# No APIs, no API keys, no external packages.
#
# Run it with:  python chatbot.py
# Type "bye" / "exit" / "quit" to end the chat.
# -----------------------------------------------------------------------------

import random
import re
from datetime import datetime

# Session memory: the bot remembers the user's name once told.
SESSION = {"name": None}


def get_time() -> str:
    """Return the current time as a friendly string."""
    return datetime.now().strftime("%I:%M %p")


def get_date() -> str:
    """Return today's date as a friendly string."""
    return datetime.now().strftime("%A, %d %B %Y")


def part_of_day() -> str:
    """Return 'morning', 'afternoon' or 'evening' from the current hour."""
    hour = datetime.now().hour
    if hour < 12:
        return "morning"
    if hour < 17:
        return "afternoon"
    return "evening"


def name_greeting() -> str:
    """' Manoj' style suffix — empty until the user tells us their name."""
    return f", {SESSION['name']}" if SESSION["name"] else ""


def _pick(replies):
    """Pick a reply at random, avoiding the exact reply given last time."""
    choices = [r for r in replies if r != _pick.last_reply] or replies
    reply = random.choice(choices)
    _pick.last_reply = reply
    return reply


_pick.last_reply = ""


def _fill(reply):
    """Fill the {time} / {date} / {part} / {name} placeholders."""
    return reply.format(time=get_time(), date=get_date(),
                        part=part_of_day(), name=name_greeting())


# Each rule is a (regex pattern, list of possible replies) pair.
# Rules are checked in order, so specific rules must come first.
RULES = [
    # --- Goodbye / exit: checked first so "bye" always ends the chat. ---
    (r"\b(bye|goodbye|good bye|see you|exit|quit)\b", [
        "Goodbye{name}! It was nice chatting with you. Have a great day!",
        "Bye{name}! Come back anytime you want to talk.",
        "See you later{name}! Take care.",
    ]),
    # --- The user tells us their name: "my name is ..." / "call me ..." ---
    # Handled by a special function below (needs to capture the name), so
    # this entry only lists the pattern; see get_response().
    # --- "What is my name?" — recall the name from this session. ---
    (r"\b(what('| i)s my name|do you know my name|who am i)\b", [
        "__recall_name__",
    ]),
    # --- Time-aware greetings: good morning / afternoon / evening. ---
    (r"\bgood (morning|afternoon|evening)\b", [
        "Good {part}{name}! How can I help you today?",
        "Good {part}{name}! Lovely to chat with you. What can I do?",
        "Good {part}! What would you like to talk about?",
    ]),
    # --- Greetings. ---
    (r"\b(hello|hi|hey|hii+|namaste|hola|heyy+)\b", [
        "Hello{name}! How can I help you today?",
        "Hi there{name}! What can I do for you?",
        "Hey{name}! Great to see you. How can I assist?",
        "Hello{name}! Ask me anything — or type 'help' to see what I can do.",
    ]),
    # --- How is the bot doing? ---
    (r"\b(how are you|how('s| is) it going|how do you feel|how are u)\b", [
        "I'm doing great, thanks for asking! How about you?",
        "I'm running perfectly today — all systems go! How are you?",
        "Feeling fantastic! What can I help you with?",
    ]),
    # --- Small talk — "what's up". ---
    (r"\b(what'?s up|whats up|sup|what'?s new|how'?s life)\b", [
        "Not much — just waiting here to chat with you! What's up with you?",
        "All good here! Just ready to answer your questions. What about you?",
        "Same old, same old — listening and learning. What are you up to today?",
    ]),
    # --- The user is bored: suggest something fun. ---
    (r"\b(i'?m bored|bored|nothing to do|i'?m feeling bored)\b", [
        "Bored? I can tell you a joke, share the time, or just chat! Try 'tell me a joke'.",
        "Let's fix that — ask me for a joke, or tell me your name and I'll remember it!",
        "Boredom is the perfect time to learn something new. Ask me 'what can you do?'",
    ]),
    # --- Bot's name. ---
    (r"\b(your name|who are you|what'?s your name|what are you called|tell me about yourself)\b", [
        "I'm CocoBot — a simple rule-based chatbot built in Python!",
        "My name is CocoBot. I was created by Manoj Kumar K for the CodSoft AI internship.",
        "I'm CocoBot, your friendly chatbot assistant! I was built from scratch in Python.",
    ]),
    # --- Who made the bot. ---
    (r"\b(who (made|created|built|designed) you|your creator|your developer|who is your (creator|maker|owner))\b", [
        "I was built by Manoj Kumar K, an AI & ML engineering student, for the CodSoft AI internship.",
        "My creator is Manoj Kumar K — he built me from scratch in Python!",
    ]),
    # --- Who is Manoj? ---
    (r"\b(who is manoj|about manoj|tell me about manoj)\b", [
        "Manoj Kumar K is an AI & ML engineering student at AMC Engineering College, Bengaluru. "
        "He built me as part of his CodSoft AI internship!",
        "Manoj is my creator — a 3rd-year B.E. student in Artificial Intelligence and Machine Learning.",
    ]),
    # --- What can it do / help. ---
    (r"\b(what can you do|what do you do|help|how can you help|your abilities|what are you capable of|what can i ask you)\b", [
        "I can chat with you, tell jokes, share the current time and date, remember your name, "
        "and answer simple questions. Try 'tell me a joke' or 'what time is it?'",
        "Here's what I can do: greet you, make small talk, tell you the time and date, "
        "crack a joke, remember your name, and keep the conversation going. Just type something!",
        "I can do a few fun things — say hello, tell me your name, ask for the time or date, "
        "or ask me for a joke. Give it a try!",
    ]),
    # --- Time. ---
    (r"\b(what('| i)s the time|time is it|current time|tell me the time|what time|time now)\b", [
        "It's {time} right now.",
        "The time is {time}.",
        "Right now it's {time}.",
    ]),
    # --- Date. ---
    (r"\b(what('| i)s the date|today'?s date|current date|what day is it|which day is it|date today|what day is today)\b", [
        "Today is {date}.",
        "It's {date} today.",
        "Today's date is {date}.",
    ]),
    # --- Jokes (10 in total). ---
    (r"\b(joke|make me laugh|tell me something funny|funny|make me smile)\b", [
        "Why don't programmers like nature? It has too many bugs!",
        "Why did the developer go broke? Because he used up all his cache!",
        "Why do Java developers wear glasses? Because they don't C#!",
        "There are only 10 kinds of people in this world: those who understand binary and those who don't.",
        "Why did the computer go to the doctor? Because it had a virus!",
        "Why did the programmer quit his job? Because he didn't get arrays!",
        "How do you comfort a JavaScript bug? You console it!",
        "Why was the computer cold? It left its Windows open!",
        "What do you call a fish without eyes? A fsh!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
    ]),
    # --- Favourite things. ---
    (r"\b(your favourite (colour|color|food|movie|song)|what'?s your favourite)\b", [
        "My favourite colour is blue — the colour of code editors at midnight!",
        "I don't eat, but if I could, I'd pick pizza. Every programmer's favourite!",
        "My favourite movie? Probably 'The Matrix' — a film about a simulated world. Fitting, right?",
    ]),
    # --- How old is the bot? ---
    (r"\b(how old are you|your age|when were you (born|made|created))\b", [
        "I was created in December 2026, so I'm brand new — just a few days old!",
        "I'm very young — I was born in December 2026 during the CodSoft AI internship.",
    ]),
    # --- Where is the bot from? ---
    (r"\b(where are you from|where do you live|your location)\b", [
        "I live inside a Python program on Manoj's computer — and now, in this chat with you!",
        "I'm from Bengaluru, India — well, my creator is. I live in the cloud of his laptop!",
    ]),
    # --- What is AI / machine learning? ---
    (r"\b(what is (ai|artificial intelligence|machine learning|ml)|explain (ai|artificial intelligence|machine learning))\b", [
        "AI is when computers are made to do tasks that normally need human intelligence — "
        "like understanding language, recognising pictures, or making decisions.",
        "Machine learning is a part of AI where computers learn patterns from data instead of "
        "being told every single rule. I'm simpler than that — I follow rules Manoj wrote for me!",
    ]),
    # --- What is Python? ---
    (r"\b(what is python|tell me about python|why python)\b", [
        "Python is a popular, beginner-friendly programming language — and the language I was built in! "
        "It's widely used in AI, data science and web development.",
        "Python is the language Manoj used to build me. It's known for being easy to read and "
        "great for AI and machine learning.",
    ]),
    # --- The CodSoft internship. ---
    (r"\b(codsoft|internship|what internship)\b", [
        "CodSoft is the virtual internship Manoj is doing in December 2026 — Artificial Intelligence, Batch DEC BATCH C39. "
        "I am Task 1 of his three tasks!",
        "I'm part of Manoj's CodSoft AI internship (December 2026). His other two tasks are a Tic-Tac-Toe AI "
        "and a movie recommendation system.",
    ]),
    # --- Love / like the bot. ---
    (r"\b(i love you|i like you|you'?re (cute|awesome|amazing|great|the best)|i like this bot)\b", [
        "Aww, thank you{name}! You're pretty awesome yourself.",
        "That made my circuits happy! Thanks{name}!",
    ]),
    # --- Sing a song / dance. ---
    (r"\b(sing (me )?(a )?song|sing|dance)\b", [
        "I'm afraid I can't sing — I have no speakers! But I can tell you a great joke instead. Just ask!",
        "Singing isn't in my code, but jokes are! Type 'tell me a joke'.",
    ]),
    # --- Meaning of life (just for fun). ---
    (r"\b(meaning of life|why are we here|what is the meaning of life)\b", [
        "42, obviously. Every programmer knows that one!",
        "The meaning of life? To learn, build cool things, and help others — like Manoj is doing right now.",
    ]),
    # --- Thanks. ---
    (r"\b(thank you|thanks|thx|thankyou|thank u)\b", [
        "You're welcome{name}! Anything else I can help with?",
        "Happy to help! Let me know if you need anything else.",
        "Anytime! That's what I'm here for.",
    ]),
    # --- User is doing well / positive small talk. ---
    (r"\b(i'?m (good|fine|great|doing well|ok|okay|awesome|happy)|i am (good|fine|great|happy)|i'?m doing (good|great|fine|well))\b", [
        "That's wonderful to hear{name}! What would you like to talk about?",
        "Glad to hear that! How can I make your day even better?",
        "Awesome! So, what can I do for you today?",
    ]),
    # --- User is sad / tired. ---
    (r"\b(i'?m (sad|tired|unhappy|upset)|i am (sad|tired)|feeling (sad|low|down))\b", [
        "I'm sorry to hear that. Want a joke to cheer you up? Just ask me for one.",
        "That sounds tough. Take a deep breath — and if a joke would help, I'm right here!",
    ]),
]

# Fallback replies for anything that matches no rule.
FALLBACKS = [
    "Hmm, I'm not sure I understand. Could you rephrase that?",
    "I didn't quite catch that. Try asking me about the time, a joke, or type 'help' to see what I can do.",
    "Interesting! I don't have an answer for that yet — I'm still learning. Ask me something else?",
    "Sorry, I don't understand that one. You can ask me for a joke, the time, or just say hello!",
    "That's a new one for me! I know about greetings, jokes, time and date — try one of those.",
]

# Pattern that captures the user's name: "my name is X" or "call me X".
NAME_PATTERN = re.compile(
    r"\b(?:my name is|call me)\s+([A-Za-z]+)", re.IGNORECASE)


def _recall_name_reply() -> str:
    """Reply when the user asks what their name is."""
    if SESSION["name"]:
        return f"Your name is {SESSION['name']} — I remembered it!"
    return ("You haven't told me your name yet! Say 'my name is ...' "
            "and I'll remember it for the rest of our chat.")


def get_response(user_input: str) -> str:
    """Return the chatbot's reply for a line of user input."""
    text = user_input.strip()
    lower = text.lower()
    if not text:
        return "You didn't type anything — go on, say something!"

    # Name capture comes first: "my name is Manoj" / "call me Manu".
    match = NAME_PATTERN.search(text)
    if match:
        name = match.group(1).capitalize()
        SESSION["name"] = name
        return _fill(_pick([
            f"Nice to meet you, {name}! I'll remember your name.",
            f"Hi {name}! Great to meet you — I'll remember that.",
            f"{name} — what a nice name! I'll remember it for our chat.",
        ]))

    for pattern, replies in RULES:
        if re.search(pattern, lower):
            reply = _pick(replies)
            if reply == "__recall_name__":
                return _recall_name_reply()
            return _fill(reply)

    return _pick(FALLBACKS)


def is_goodbye(user_input: str) -> bool:
    """True if the user wants to end the chat."""
    return bool(re.search(r"\b(bye|goodbye|good bye|see you|exit|quit)\b",
                          user_input.strip().lower()))


def main() -> None:
    print("=" * 55)
    print("  CocoBot — Rule-Based Chatbot  (CodSoft AI Internship)")
    print("  Built by Manoj Kumar K in pure Python")
    print("  Type 'bye' to exit.")
    print("=" * 55)

    while True:
        try:
            user_input = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nCocoBot: Goodbye! It was nice chatting with you.")
            break

        reply = get_response(user_input)
        print(f"CocoBot: {reply}")

        if is_goodbye(user_input):
            break


if __name__ == "__main__":
    main()
