"""
01_defining_functions.py — Defining and calling functions.

RUN IT:
    python3 03_functions/01_defining_functions.py

WHAT YOU WILL LEARN
-------------------
* Defining a function with `def`.
* Parameters vs arguments.
* Returning values (and what happens when you don't).
* Returning multiple values.
* Docstrings — documenting what a function does.
* Why functions make code reusable and testable.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. THE SIMPLEST FUNCTION
# ===========================================================================
# `def` defines a function. The indented block below is the function "body".
# The body does NOT run when Python reads the `def` line — only when CALLED.
def say_hello():
    """A docstring: the text right under `def` explaining the function."""
    print("  Hello from inside a function!")


# ===========================================================================
# 2. A FUNCTION WITH PARAMETERS
# ===========================================================================
# `name` is a PARAMETER — a placeholder named in the definition.
# The value you pass in when calling is an ARGUMENT.
def greet(name):
    """Print a greeting for the given name."""
    print(f"  Hello, {name}!")


# ===========================================================================
# 3. A FUNCTION THAT RETURNS A VALUE
# ===========================================================================
# `return` hands a value back to whoever called the function. Execution of the
# function STOPS at `return`. A function with no `return` gives back `None`.
def add(a, b):
    """Return the sum of a and b."""
    return a + b


def shout(text):
    """Return text in uppercase with an exclamation mark."""
    return text.upper() + "!"


# ===========================================================================
# 4. RETURNING MULTIPLE VALUES
# ===========================================================================
# Python returns multiple values by packing them into a tuple. The caller can
# unpack them into separate variables (see section 01, file 06).
def min_and_max(numbers):
    """Return both the smallest and largest number in a list."""
    return min(numbers), max(numbers)


# ===========================================================================
# 5. A FUNCTION WITH AN early return
# ===========================================================================
# You can `return` from several places. The first one reached wins.
def classify_number(n):
    """Return 'negative', 'zero', or 'positive'."""
    if n < 0:
        return "negative"
    if n == 0:
        return "zero"
    return "positive"


# ===========================================================================
# 6. A REALISTIC HELPER — building an LLM message
# ===========================================================================
# Functions let you give a name to a repeated task. This one builds the
# {"role": ..., "content": ...} dictionary an LLM expects.
def make_message(role, content):
    """Build a single chat-message dictionary for an LLM API call."""
    return {"role": role, "content": content}


def main() -> None:
    # =======================================================================
    section("Calling a no-argument function")
    # Calling = the function name followed by parentheses.
    say_hello()
    say_hello()           # reusable — call it as many times as you want

    # =======================================================================
    section("Passing arguments")
    greet("Ada")
    greet("Grace")

    # =======================================================================
    section("Using returned values")
    # The returned value can be stored in a variable...
    total = add(3, 4)
    print("  add(3, 4) returned:", total)
    # ...used directly in another expression...
    print("  add(10, add(5, 5)) =", add(10, add(5, 5)))
    # ...or printed inline.
    print("  shout('hello') =", shout("hello"))

    # =======================================================================
    section("Functions that return None")
    # `greet` has no `return`, so it gives back None.
    result = greet("Bob")
    print("  greet() returned:", result, "(no return statement -> None)")

    # =======================================================================
    section("Returning multiple values")
    low, high = min_and_max([42, 7, 99, 1, 23])
    print(f"  lowest={low}, highest={high}")

    # =======================================================================
    section("Early return")
    for n in [-5, 0, 17]:
        print(f"  {n:>3} is {classify_number(n)}")

    # =======================================================================
    section("A realistic helper")
    msg = make_message("user", "What is an AI agent?")
    print("  built message:", msg)

    conversation = [
        make_message("system", "You are helpful."),
        make_message("user", "Hi!"),
    ]
    print("  built a conversation of", len(conversation), "messages")

    # =======================================================================
    section("Why functions?")
    print("""
    * Reuse      — write the logic once, call it everywhere.
    * Naming     — make_message() reads better than a raw dict literal.
    * Testing    — small functions are easy to test in isolation.
    * Change     — fix a bug in one place, not twenty copies.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def estimate_cost(tokens, price_per_1k):
    #     return (tokens / 1000) * price_per_1k
    # print("Cost:", estimate_cost(2500, 0.0002))


if __name__ == "__main__":
    main()
    your_turn()
