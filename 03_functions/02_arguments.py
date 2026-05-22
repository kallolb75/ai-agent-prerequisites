"""
02_arguments.py — All the ways to pass arguments to a function.

RUN IT:
    python3 03_functions/02_arguments.py

WHAT YOU WILL LEARN
-------------------
* Positional vs keyword arguments.
* Default parameter values.
* The mutable-default-argument trap (a famous Python bug).
* *args  — accept any number of positional arguments.
* **kwargs — accept any number of keyword arguments.
* Unpacking arguments with * and **.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. POSITIONAL vs KEYWORD ARGUMENTS
# ===========================================================================
def describe_pet(name, species, age):
    """All three parameters are required."""
    return f"{name} is a {age}-year-old {species}"


# ===========================================================================
# 2. DEFAULT PARAMETER VALUES
# ===========================================================================
# A parameter with `= value` becomes OPTIONAL. If the caller omits it, the
# default is used. Parameters WITH defaults must come AFTER those without.
def call_llm(prompt, model="gpt-4o-mini", temperature=0.7, max_tokens=256):
    """Pretend to call an LLM. Only `prompt` is required."""
    return (
        f"[call] model={model}, temp={temperature}, "
        f"max_tokens={max_tokens}, prompt={prompt!r}"
    )


# ===========================================================================
# 3. THE MUTABLE DEFAULT ARGUMENT TRAP
# ===========================================================================
# A default value is created ONCE, when the function is defined — not on every
# call. So a mutable default (list/dict/set) is SHARED across all calls. Bug!
def bad_append(item, bucket=[]):          # <-- DON'T DO THIS
    bucket.append(item)
    return bucket


# THE FIX: default to None, then create a fresh object inside the function.
def good_append(item, bucket=None):       # <-- DO THIS
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


# ===========================================================================
# 4. *args — ANY NUMBER OF POSITIONAL ARGUMENTS
# ===========================================================================
# `*args` collects all extra positional arguments into a TUPLE.
def total(*numbers):
    """Sum however many numbers are passed in."""
    print(f"    (received {len(numbers)} numbers: {numbers})")
    result = 0
    for n in numbers:
        result += n
    return result


# ===========================================================================
# 5. **kwargs — ANY NUMBER OF KEYWORD ARGUMENTS
# ===========================================================================
# `**kwargs` collects all extra keyword arguments into a DICTIONARY.
def make_request(url, **options):
    """Pretend to build an HTTP request with arbitrary options."""
    print(f"    request to {url}")
    for key, value in options.items():
        print(f"      option {key} = {value}")


# ===========================================================================
# 6. EVERYTHING TOGETHER
# ===========================================================================
# Order is fixed: normal params, then *args, then keyword params, then **kwargs.
def log_event(event, *tags, level="INFO", **metadata):
    """Demonstrate the full parameter ordering."""
    print(f"    [{level}] {event}")
    if tags:
        print(f"      tags: {tags}")
    if metadata:
        print(f"      metadata: {metadata}")


def main() -> None:
    # =======================================================================
    section("Positional vs keyword arguments")

    # Positional: arguments matched to parameters BY ORDER.
    print(" ", describe_pet("Rex", "dog", 3))

    # Keyword: arguments matched BY NAME — order no longer matters, and the
    # call is far more readable.
    print(" ", describe_pet(species="cat", age=2, name="Whiskers"))

    # You may mix them, but positional arguments must come first.
    print(" ", describe_pet("Bella", age=5, species="rabbit"))

    # =======================================================================
    section("Default parameter values")

    # Only the required `prompt` — everything else uses its default.
    print(" ", call_llm("Hello"))
    # Override just one default, by name.
    print(" ", call_llm("Be creative", temperature=1.2))
    # Override several.
    print(" ", call_llm("Summarise", model="gpt-4o", max_tokens=50))

    # =======================================================================
    section("The mutable default argument trap")

    print("  bad_append — notice the list keeps growing across calls:")
    print("   ", bad_append("a"))      # ['a']
    print("   ", bad_append("b"))      # ['a', 'b']  <- 'a' leaked in! BUG
    print("   ", bad_append("c"))      # ['a', 'b', 'c']

    print("  good_append — each call starts fresh:")
    print("   ", good_append("a"))     # ['a']
    print("   ", good_append("b"))     # ['b']  <- correct
    print("   ", good_append("c"))     # ['c']

    # =======================================================================
    section("*args — any number of positional arguments")

    print("  total(1, 2, 3)        =", total(1, 2, 3))
    print("  total(10, 20)         =", total(10, 20))
    print("  total()               =", total())

    # =======================================================================
    section("**kwargs — any number of keyword arguments")

    make_request("https://api.example.com", timeout=30, retries=3, verify=True)

    # =======================================================================
    section("Full parameter ordering")

    log_event("agent_started")
    log_event("tool_called", "search", "external", level="DEBUG", duration_ms=42)

    # =======================================================================
    section("Unpacking arguments with * and **")

    # A `*` before a list/tuple spreads it into positional arguments.
    nums = [4, 5, 6]
    print("  total(*[4, 5, 6])     =", total(*nums))

    # A `**` before a dict spreads it into keyword arguments.
    settings = {"model": "gpt-4o", "temperature": 0.1}
    print(" ", call_llm("Unpacked call", **settings))


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def greet(name, greeting="Hello"):
    #     return f"{greeting}, {name}!"
    # print(greet("Ada"))
    # print(greet("Ada", greeting="Welcome"))


if __name__ == "__main__":
    main()
    your_turn()
