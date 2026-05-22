"""
05_type_hints.py — Type hints: documenting the types your code expects.

RUN IT:
    python3 03_functions/05_type_hints.py

WHAT YOU WILL LEARN
-------------------
* What type hints are — and what they are NOT.
* Hinting variables, parameters, and return values.
* Container hints: list[int], dict[str, float], etc.
* Optional values and unions.
* Why agent code is full of type hints.

IMPORTANT: Python does NOT enforce type hints at runtime. They are documentation
for humans and for tools (editors, the `mypy` type checker). Your code runs the
same with or without them — but with them, mistakes are caught earlier and the
code is far easier to read.
"""

# Modern Python (3.10+) lets you write `int | None` directly. For older syntax
# you would import Optional/Union from `typing`. We use the modern form here.
from typing import Callable


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. HINTING PARAMETERS AND RETURN VALUES
# ===========================================================================
# Syntax:  def name(param: TYPE) -> RETURN_TYPE:
def add(a: int, b: int) -> int:
    """Both inputs are ints; the result is an int."""
    return a + b


def greet(name: str) -> str:
    """Takes a str, returns a str."""
    return f"Hello, {name}!"


def log_message(text: str) -> None:
    """`-> None` means this function does not return a useful value."""
    print(f"  LOG: {text}")


# ===========================================================================
# 2. CONTAINER TYPE HINTS
# ===========================================================================
# Describe what is INSIDE a container:
#   list[int]            a list of ints
#   dict[str, float]     a dict with str keys and float values
#   tuple[int, int]      a tuple of exactly two ints
def average(numbers: list[float]) -> float:
    """Take a list of floats, return their average as a float."""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def count_words(text: str) -> dict[str, int]:
    """Return a mapping of each word to how many times it appears."""
    counts: dict[str, int] = {}        # you can hint a variable too
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


# ===========================================================================
# 3. OPTIONAL VALUES — "this might be None"
# ===========================================================================
# `X | None` means "either an X or None". This is extremely common: a lookup
# that might fail, a setting that might be unset, an answer not yet produced.
def find_tool(name: str, registry: dict[str, str]) -> str | None:
    """Return the tool's description, or None if the tool is unknown."""
    return registry.get(name)        # .get() already returns None when missing


# ===========================================================================
# 4. UNION TYPES — "one of several types"
# ===========================================================================
# `int | float` means the value may be an int OR a float.
def describe_number(value: int | float) -> str:
    kind = "whole" if isinstance(value, int) else "decimal"
    return f"{value} is a {kind} number"


# ===========================================================================
# 5. HINTING A FUNCTION ARGUMENT (Callable)
# ===========================================================================
# `Callable[[ARG_TYPES], RETURN_TYPE]` describes a function value.
# Here: a function taking one int and returning one int.
def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)


# ===========================================================================
# 6. A REALISTIC, FULLY-HINTED AGENT FUNCTION
# ===========================================================================
def build_chat_request(
    messages: list[dict[str, str]],
    model: str = "gpt-4o-mini",
    temperature: float = 0.7,
    max_tokens: int | None = None,
) -> dict[str, object]:
    """
    Build the request body for a chat-completion API call.

    The signature alone tells a reader EXACTLY what shape of data to pass and
    what they get back — that is the real value of type hints.
    """
    request: dict[str, object] = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }
    if max_tokens is not None:
        request["max_tokens"] = max_tokens
    return request


def main() -> None:
    # =======================================================================
    section("Basic hinted functions")
    print("  add(2, 3)        =", add(2, 3))
    print("  greet('Ada')     =", greet("Ada"))
    log_message("this function returns None")

    # =======================================================================
    section("Container hints")
    print("  average([1, 2, 3, 4]) =", average([1.0, 2.0, 3.0, 4.0]))
    print("  count_words(...)      =",
          count_words("ai agent ai system ai"))

    # =======================================================================
    section("Optional values (X | None)")
    registry = {"search": "search the web", "calc": "do math"}
    print("  find_tool('search') =", find_tool("search", registry))
    print("  find_tool('fly')    =", find_tool("fly", registry), "(None = not found)")

    # =======================================================================
    section("Union types")
    print(" ", describe_number(7))
    print(" ", describe_number(3.14))

    # =======================================================================
    section("Callable argument")
    print("  apply(lambda x: x * x, 9) =", apply(lambda x: x * x, 9))

    # =======================================================================
    section("A fully-hinted agent function")
    request = build_chat_request(
        messages=[{"role": "user", "content": "Hi"}],
        temperature=0.2,
        max_tokens=100,
    )
    print("  built request:")
    for key, value in request.items():
        print(f"    {key}: {value}")

    # =======================================================================
    section("Remember")
    print("""
    * Type hints are NOT enforced at runtime — passing the wrong type still
      "works" until something else breaks. They are for humans and tools.
    * Install the `mypy` checker (`pip install mypy`) and run `mypy file.py`
      to catch type mistakes BEFORE you run the program.
    * The OpenAI SDK and virtually all modern agent code use hints heavily —
      get comfortable reading them.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def repeat(text: str, times: int = 2) -> str:
    #     return text * times
    # print(repeat("ab"))
    # print(repeat("xy", times=4))


if __name__ == "__main__":
    main()
    your_turn()
