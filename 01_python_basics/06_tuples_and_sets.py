"""
06_tuples_and_sets.py — Tuples (immutable sequences) and sets (unique items).

RUN IT:
    python3 01_python_basics/06_tuples_and_sets.py

WHAT YOU WILL LEARN
-------------------
* Tuples: like lists, but FROZEN (cannot be changed after creation).
* Tuple unpacking — a clean way to assign several variables at once.
* Sets: unordered collections that automatically discard duplicates.
* Set operations: union, intersection, difference.
* When to reach for each of the four core containers.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. TUPLES — "READ-ONLY LISTS"
    # =======================================================================
    # Written with PARENTHESES. Once created, a tuple cannot be modified.
    # Use a tuple for a fixed group of values that belong together.
    section("Tuples")

    point = (10, 20)                 # an (x, y) coordinate
    rgb = (255, 128, 0)              # a colour
    single = (42,)                   # a ONE-item tuple NEEDS the trailing comma

    print("point  =", point, " type:", type(point))
    print("rgb    =", rgb)
    print("single =", single, " (the comma is what makes it a tuple)")

    # Indexing and slicing work exactly like lists.
    print("point[0] =", point[0])
    print("rgb[-1]  =", rgb[-1])

    # But you CANNOT change a tuple — this would raise a TypeError:
    #     point[0] = 99
    print("Tuples are immutable: point[0] = 99 would raise TypeError.")

    # =======================================================================
    # 2. TUPLE UNPACKING
    # =======================================================================
    # Assign every element of a tuple (or list) to its own variable in one line.
    section("Tuple unpacking")

    x, y = point                     # x becomes 10, y becomes 20
    print(f"Unpacked point -> x={x}, y={y}")

    # Functions often return a tuple; you unpack it at the call site.
    def get_token_usage() -> tuple[int, int]:
        """Return (prompt_tokens, completion_tokens) as a tuple."""
        return (12, 8)

    prompt_tokens, completion_tokens = get_token_usage()
    print(f"prompt={prompt_tokens}, completion={completion_tokens}")

    # The famous one-line variable swap uses tuple packing/unpacking:
    a, b = 1, 2
    a, b = b, a
    print(f"After swap: a={a}, b={b}")

    # `enumerate()` and dict `.items()` (seen earlier) each yield tuples.
    for index, value in enumerate(["red", "green"]):
        print(f"  index {index} -> {value}")

    # =======================================================================
    # 3. SETS — COLLECTIONS OF UNIQUE ITEMS
    # =======================================================================
    # Written with curly braces, like a dict but with NO colons / values.
    # A set has NO order and CANNOT contain duplicates.
    section("Sets")

    # Duplicates are silently dropped on creation.
    tools_used = {"search", "search", "calculator", "search", "summarise"}
    print("tools_used =", tools_used, " (duplicates removed automatically)")
    print("len        =", len(tools_used))

    # IMPORTANT: an EMPTY set must be made with set(), not {} (that is a dict).
    empty_set = set()
    print("empty set  =", empty_set, " type:", type(empty_set))

    # A fast way to remove duplicates from a list: convert to a set and back.
    raw = ["a", "b", "a", "c", "b", "a"]
    unique = list(set(raw))
    print("dedupe a list:", raw, "->", unique)

    # Adding and removing.
    tools_used.add("translate")
    tools_used.discard("calculator")   # .discard() won't error if item is absent
    print("after add/discard:", tools_used)

    # Membership tests on a set are extremely fast — great for "have I seen X?"
    print('"search" in tools_used    ->', "search" in tools_used)
    print('"unknown" in tools_used   ->', "unknown" in tools_used)

    # =======================================================================
    # 4. SET MATH — COMPARING TWO SETS
    # =======================================================================
    section("Set operations")

    available = {"search", "calculator", "summarise", "translate"}
    used = {"search", "summarise"}

    print("available =", available)
    print("used      =", used)
    print("union        (available | used) =", available | used)
    print("intersection (available & used) =", available & used)
    print("difference   (available - used) =", available - used,
          " <- tools NOT yet used")
    print("subset?      (used <= available)=", used <= available)

    # =======================================================================
    # 5. CHOOSING THE RIGHT CONTAINER
    # =======================================================================
    section("Which container should I use?")
    print("""
    list  []          ordered, changeable, allows duplicates
                      -> conversation history, search results, steps

    dict  {k: v}      key -> value lookup
                      -> a chat message, an API request/response (JSON)

    tuple ()          ordered, FIXED (immutable)
                      -> a coordinate, a function returning multiple values

    set   {a, b}      unordered, UNIQUE items, very fast membership tests
                      -> "which tools have I already used?", deduplication
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # seen_urls = set()
    # for url in ["a.com", "b.com", "a.com", "c.com", "b.com"]:
    #     seen_urls.add(url)
    # print("Unique URLs visited:", len(seen_urls), "->", seen_urls)


if __name__ == "__main__":
    main()
    your_turn()
