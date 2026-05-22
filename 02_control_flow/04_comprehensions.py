"""
04_comprehensions.py — Comprehensions: concise ways to build collections.

RUN IT:
    python3 02_control_flow/04_comprehensions.py

WHAT YOU WILL LEARN
-------------------
* List comprehensions — transform/filter a list in one readable line.
* Dict and set comprehensions.
* When a comprehension helps readability and when a plain loop is clearer.

A comprehension is "syntactic sugar": it does the same thing as a for loop, just
shorter. You will see them constantly in agent code that reshapes API data.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. FROM A LOOP TO A LIST COMPREHENSION
    # =======================================================================
    section("The same task, two ways")

    # GOAL: a list of each number squared.

    # The long way — a for loop that appends to a result list.
    squares_loop = []
    for n in range(1, 6):
        squares_loop.append(n * n)
    print("with a for loop      :", squares_loop)

    # The comprehension way — one line. Read it as:
    #   "n * n   FOR each n   IN range(1, 6)"
    squares_comp = [n * n for n in range(1, 6)]
    print("with a comprehension :", squares_comp)

    # =======================================================================
    # 2. COMPREHENSION WITH A CONDITION (filtering)
    # =======================================================================
    # Add `if CONDITION` at the end to KEEP only some items.
    section("Filtering with if")

    numbers = list(range(1, 21))

    evens = [n for n in numbers if n % 2 == 0]
    print("even numbers 1-20 :", evens)

    big = [n for n in numbers if n > 15]
    print("numbers above 15  :", big)

    # =======================================================================
    # 3. TRANSFORMING STRINGS
    # =======================================================================
    section("Transforming strings")

    tools = ["search", "calculator", "summarise"]

    upper_tools = [t.upper() for t in tools]
    print("uppercased   :", upper_tools)

    lengths = [len(t) for t in tools]
    print("name lengths :", lengths)

    short_tools = [t for t in tools if len(t) <= 6]
    print("short names  :", short_tools)

    # =======================================================================
    # 4. EXTRACTING DATA FROM A LIST OF DICTS  (a real agent task)
    # =======================================================================
    # This pattern appears whenever you process API results.
    section("Extracting from a list of dicts")

    search_results = [
        {"title": "Python basics", "score": 0.91},
        {"title": "AI agents 101", "score": 0.72},
        {"title": "Advanced LLMs", "score": 0.95},
        {"title": "Old article",   "score": 0.40},
    ]

    # Just the titles:
    titles = [result["title"] for result in search_results]
    print("all titles      :", titles)

    # Only titles of HIGH-scoring results:
    good_titles = [r["title"] for r in search_results if r["score"] >= 0.7]
    print("high-score only :", good_titles)

    # =======================================================================
    # 5. if/else INSIDE A COMPREHENSION
    # =======================================================================
    # Note the position: an `if` used to CHOOSE A VALUE goes BEFORE `for`;
    # an `if` used to FILTER goes AFTER `for`.
    section("if/else to choose a value")

    scores = [0.91, 0.72, 0.95, 0.40]
    labels = ["pass" if s >= 0.7 else "fail" for s in scores]
    print("scores :", scores)
    print("labels :", labels)

    # =======================================================================
    # 6. DICT COMPREHENSIONS
    # =======================================================================
    # Same idea, but build a dictionary: {KEY: VALUE for ... in ...}
    section("Dict comprehensions")

    name_to_length = {t: len(t) for t in tools}
    print("name -> length :", name_to_length)

    # Build a lookup from two parallel lists using zip().
    ids = [101, 102, 103]
    names = ["alice", "bob", "carol"]
    id_to_name = {i: n for i, n in zip(ids, names)}
    print("id -> name     :", id_to_name)

    # =======================================================================
    # 7. SET COMPREHENSIONS
    # =======================================================================
    # Curly braces, no colon -> a set (duplicates removed automatically).
    section("Set comprehensions")

    words = ["ai", "agent", "ai", "python", "agent", "ai"]
    unique_lengths = {len(w) for w in words}
    print("unique word lengths :", unique_lengths)

    # =======================================================================
    # 8. WHEN *NOT* TO USE A COMPREHENSION
    # =======================================================================
    section("Readability warning")
    print("""
    Comprehensions are great for SIMPLE transform/filter operations.
    If a comprehension needs nested loops, multiple conditions, or side
    effects (like printing), a normal for loop is clearer. Optimise for the
    next person reading the code — that person is usually future-you.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # prices = [10, 25, 3, 99, 47, 8]
    # affordable = [p for p in prices if p <= 25]
    # print("Affordable prices:", affordable)
    # doubled = [p * 2 for p in prices]
    # print("Doubled prices:", doubled)


if __name__ == "__main__":
    main()
    your_turn()
