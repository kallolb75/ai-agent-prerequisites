"""
03_lambdas_and_higher_order.py — Anonymous functions and functions as values.

RUN IT:
    python3 03_functions/03_lambdas_and_higher_order.py

WHAT YOU WILL LEARN
-------------------
* Functions are "first-class": you can store them in variables and pass them
  around like any other value.
* lambda — a tiny, unnamed, one-expression function.
* Higher-order functions: sorted(key=...), map(), filter().
* Returning a function from a function.

WHY THIS MATTERS FOR AGENTS
---------------------------
An agent keeps a REGISTRY of tools — a dictionary mapping a tool name to the
function that implements it. Storing functions as values is what makes that work.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. FUNCTIONS ARE VALUES
    # =======================================================================
    # A function name (without parentheses) refers to the function itself.
    # WITH parentheses, you CALL it. That distinction is the whole idea here.
    section("Functions are values")

    def double(x):
        return x * 2

    # Assign the function object to another name — no parentheses.
    operation = double
    print("  operation is:", operation)
    print("  operation(21) =", operation(21), "(called via the new name)")

    # =======================================================================
    # 2. PASSING A FUNCTION AS AN ARGUMENT
    # =======================================================================
    # A "higher-order function" is one that takes or returns another function.
    section("Passing a function as an argument")

    def apply_twice(func, value):
        """Call `func` on `value`, then on the result again."""
        return func(func(value))

    print("  apply_twice(double, 5) =", apply_twice(double, 5))  # 5 -> 10 -> 20

    # =======================================================================
    # 3. lambda — A FUNCTION WITHOUT A NAME
    # =======================================================================
    # `lambda params: expression` is a function in one line. It can hold ONE
    # expression (no statements), and its value is automatically returned.
    section("lambda expressions")

    # These two definitions are equivalent:
    def triple_def(x):
        return x * 3

    triple_lambda = lambda x: x * 3       # noqa: E731 (shown here for teaching)

    print("  triple_def(4)    =", triple_def(4))
    print("  triple_lambda(4) =", triple_lambda(4))

    # Lambdas shine when you need a throwaway function as an argument.
    print("  apply_twice(lambda n: n + 1, 10) =",
          apply_twice(lambda n: n + 1, 10))

    # =======================================================================
    # 4. sorted() WITH A key FUNCTION
    # =======================================================================
    # `key` takes a function that turns each item into the value to sort BY.
    # This is the single most common place beginners meet lambdas.
    section("sorted(key=...)")

    results = [
        {"title": "Old article",   "score": 0.40},
        {"title": "AI agents 101", "score": 0.72},
        {"title": "Advanced LLMs", "score": 0.95},
        {"title": "Python basics", "score": 0.91},
    ]

    # Sort the dicts by their "score" value, highest first.
    ranked = sorted(results, key=lambda r: r["score"], reverse=True)
    print("  ranked by score:")
    for r in ranked:
        print(f"    {r['score']:.2f}  {r['title']}")

    words = ["agent", "ai", "python", "llm"]
    print("  sorted by length:", sorted(words, key=lambda w: len(w)))
    print("  sorted by length (key=len):", sorted(words, key=len))

    # =======================================================================
    # 5. map() AND filter()
    # =======================================================================
    # map(func, seq)    -> applies func to every item.
    # filter(func, seq) -> keeps items where func returns True.
    # Both return lazy iterators, so wrap them in list() to see the result.
    # NOTE: a comprehension (section 02) usually reads better — both are shown.
    section("map() and filter()")

    numbers = [1, 2, 3, 4, 5, 6]

    squared = list(map(lambda n: n * n, numbers))
    print("  map  -> squares :", squared)
    print("  same with a comprehension:", [n * n for n in numbers])

    evens = list(filter(lambda n: n % 2 == 0, numbers))
    print("  filter -> evens :", evens)
    print("  same with a comprehension:", [n for n in numbers if n % 2 == 0])

    # =======================================================================
    # 6. A FUNCTION REGISTRY — THE AGENT PATTERN
    # =======================================================================
    # Map tool NAMES to the FUNCTIONS that implement them. The agent looks up
    # a function by name and calls it. This is exactly how tool dispatch works.
    section("A tool registry (dict of functions)")

    def tool_uppercase(text):
        return text.upper()

    def tool_reverse(text):
        return text[::-1]

    def tool_word_count(text):
        return len(text.split())

    # The registry: name -> function object (note: no parentheses).
    TOOLS = {
        "uppercase": tool_uppercase,
        "reverse": tool_reverse,
        "word_count": tool_word_count,
    }

    def run_tool(name, argument):
        """Look up a tool by name and call it."""
        if name not in TOOLS:
            return f"(unknown tool: {name})"
        func = TOOLS[name]            # get the function object
        return func(argument)         # NOW call it

    sample = "build an ai agent"
    for tool_name in ["uppercase", "reverse", "word_count", "fly"]:
        print(f"  run_tool({tool_name!r}) -> {run_tool(tool_name, sample)}")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # people = [("Ada", 36), ("Bob", 28), ("Cara", 41)]
    # youngest_first = sorted(people, key=lambda person: person[1])
    # print(youngest_first)


if __name__ == "__main__":
    main()
    your_turn()
