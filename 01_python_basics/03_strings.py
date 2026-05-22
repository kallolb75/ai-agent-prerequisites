"""
03_strings.py — Working with text (the `str` type).

RUN IT:
    python3 01_python_basics/03_strings.py

WHY STRINGS MATTER FOR AGENTS
-----------------------------
An LLM takes a string as input (the "prompt") and returns a string as output.
Almost everything an agent does involves building, slicing, and inspecting text.
This is one of the most important files in section 01.

WHAT YOU WILL LEARN
-------------------
* Creating strings, including multi-line strings.
* Indexing and slicing — grabbing pieces of text.
* The most useful string methods.
* f-strings — the modern way to build text from variables.
* Escape characters and raw strings.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. CREATING STRINGS
    # =======================================================================
    section("Creating strings")

    single = 'single quotes'
    double = "double quotes"      # identical to single quotes; pick one and stay consistent
    print(single)
    print(double)

    # Triple quotes create a MULTI-LINE string. Great for long prompts.
    system_prompt = """You are a helpful research assistant.
Answer concisely.
Cite your sources."""
    print("A multi-line prompt:")
    print(system_prompt)

    # An empty string has length 0. It is "falsy" (counts as False).
    empty = ""
    print("Length of empty string:", len(empty))

    # =======================================================================
    # 2. INDEXING — GET ONE CHARACTER
    # =======================================================================
    # Each character has a position (index). Indexing STARTS AT 0.
    # Negative indexes count from the end: -1 is the last character.
    section("Indexing")

    word = "AGENT"
    #        01234        <- positive indexes
    #       -5-4-3-2-1    <- negative indexes
    print("word          =", word)
    print("word[0]       =", word[0], "(first character)")
    print("word[4]       =", word[4], "(fifth character)")
    print("word[-1]      =", word[-1], "(last character)")
    print("len(word)     =", len(word), "(number of characters)")

    # =======================================================================
    # 3. SLICING — GET A SUBSTRING
    # =======================================================================
    # Syntax: text[start:stop]  -> from `start` UP TO BUT NOT INCLUDING `stop`.
    section("Slicing")

    text = "Build an AI Agent"
    #       0123456789...
    print("text            =", text)
    print("text[0:5]       =", text[0:5], "  (characters 0,1,2,3,4)")
    print("text[:5]        =", text[:5], "  (omit start -> begins at 0)")
    print("text[9:]        =", text[9:], "  (omit stop -> runs to the end)")
    print("text[-5:]       =", text[-5:], "      (last 5 characters)")
    print("text[::2]       =", text[::2], "   (step of 2 — every other char)")
    print("text[::-1]      =", text[::-1], "  (step of -1 — reverses the string)")

    # =======================================================================
    # 4. STRINGS ARE IMMUTABLE
    # =======================================================================
    # You cannot change a character in place. Instead you build a NEW string.
    section("Strings are immutable")

    name = "ada"
    # name[0] = "A"            # <- this would raise a TypeError
    name = "A" + name[1:]      # build a new string instead
    print('Capitalised manually:', name)

    # =======================================================================
    # 5. USEFUL STRING METHODS
    # =======================================================================
    # A "method" is a function attached to a value, called with a dot.
    # None of these change the original string — each returns a NEW one.
    section("String methods")

    messy = "   Hello, AGENT World!   "
    print(f"original           = {messy!r}")            # !r shows the quotes/spaces
    print(f".strip()           = {messy.strip()!r}      (removes outer whitespace)")
    print(f".lower()           = {messy.lower()!r}")
    print(f".upper()           = {messy.upper()!r}")
    print(f".replace()         = {messy.replace('AGENT', 'Python')!r}")

    sentence = "search,calculate,summarise"
    parts = sentence.split(",")        # split into a LIST on each comma
    print(".split(',')        =", parts)
    rejoined = " -> ".join(parts)      # join a list back into a string
    print(".join(...)         =", rejoined)

    # Methods that ASK A QUESTION return a bool — handy in `if` statements.
    reply = "Final Answer: 42"
    print('.startswith("Final") ->', reply.startswith("Final"))
    print('.endswith("42")      ->', reply.endswith("42"))
    print('"Answer" in reply    ->', "Answer" in reply, "(the `in` operator)")
    print('.find("Answer")      ->', reply.find("Answer"), "(index where it starts)")
    print('"42".isdigit()       ->', "42".isdigit())

    # =======================================================================
    # 6. f-STRINGS — BUILDING TEXT FROM VARIABLES
    # =======================================================================
    # Put an `f` before the quote, then drop variables inside { } braces.
    # This is THE modern way to assemble prompts and messages.
    section("f-strings")

    tool = "web_search"
    query = "latest AI news"
    attempt = 2

    message = f"Calling tool '{tool}' with query '{query}' (attempt {attempt})"
    print(message)

    # f-strings can run expressions and format numbers inside the braces.
    score = 0.876543
    print(f"Score rounded to 2 dp: {score:.2f}")
    print(f"Score as a percentage: {score:.1%}")
    print(f"Padded number: {attempt:03d}")          # 003 — pad with zeros to width 3
    print(f"2 + 2 inside an f-string = {2 + 2}")

    # =======================================================================
    # 7. ESCAPE CHARACTERS & RAW STRINGS
    # =======================================================================
    section("Escape characters")

    # A backslash starts an "escape sequence": \n = newline, \t = tab.
    print("Line one\nLine two")
    print("Column1\tColumn2")
    print("She said \"hello\"")     # escape quotes inside the same quote type

    # A raw string (prefix r) treats backslashes literally — useful for paths.
    print(r"Raw string keeps the backslash: C:\new\folder")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # raw_reply = "  Thought: I should search the web  "
    # cleaned = raw_reply.strip()
    # print(f"Cleaned reply: {cleaned!r}")
    # print("Starts with 'Thought'?", cleaned.startswith("Thought"))


if __name__ == "__main__":
    main()
    your_turn()
