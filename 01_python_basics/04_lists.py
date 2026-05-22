"""
04_lists.py — Lists: ordered, changeable collections.

RUN IT:
    python3 01_python_basics/04_lists.py

WHY LISTS MATTER FOR AGENTS
---------------------------
An agent's CONVERSATION HISTORY is a list of messages. A list of available TOOLS,
a list of SEARCH RESULTS, a list of STEPS taken — lists are everywhere.

WHAT YOU WILL LEARN
-------------------
* Creating lists and accessing items by index.
* Adding, removing, and changing items (lists are "mutable").
* Slicing, sorting, searching, and looping over lists.
* Nested lists and the important copy-vs-reference gotcha.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. CREATING LISTS
    # =======================================================================
    # A list is written with square brackets, items separated by commas.
    # A list can hold ANY types, even mixed — though usually you keep them uniform.
    section("Creating lists")

    tools = ["search", "calculator", "summarise"]
    numbers = [10, 20, 30, 40, 50]
    empty = []                       # an empty list
    mixed = ["text", 42, True, None] # legal, but uncommon in practice

    print("tools   =", tools)
    print("numbers =", numbers)
    print("empty   =", empty, "  length:", len(empty))
    print("mixed   =", mixed)

    # =======================================================================
    # 2. ACCESSING ITEMS — same indexing/slicing rules as strings
    # =======================================================================
    section("Accessing items")

    print("tools[0]   =", tools[0],  "(first item)")
    print("tools[-1]  =", tools[-1], "(last item)")
    print("tools[0:2] =", tools[0:2], "(a slice — itself a new list)")

    # =======================================================================
    # 3. LISTS ARE MUTABLE — you can change them in place
    # =======================================================================
    section("Changing a list")

    history = ["user: hi"]
    print("start:           ", history)

    history.append("assistant: hello")     # add ONE item to the end
    print("after append:    ", history)

    history.insert(0, "system: be kind")   # insert at a specific index
    print("after insert:    ", history)

    history.extend(["user: bye", "assistant: goodbye"])  # add MANY items
    print("after extend:    ", history)

    history[1] = "user: hello there"       # overwrite by index
    print("after item edit: ", history)

    removed = history.pop()                # remove & return the LAST item
    print("pop() returned:  ", removed)
    print("after pop:       ", history)

    history.remove("system: be kind")      # remove the first matching VALUE
    print("after remove:    ", history)

    # =======================================================================
    # 4. SEARCHING AND COUNTING
    # =======================================================================
    section("Searching")

    votes = ["yes", "no", "yes", "yes", "no"]
    print("votes                =", votes)
    print('"yes" in votes       ->', "yes" in votes)     # membership test
    print('votes.count("yes")   ->', votes.count("yes")) # how many times
    print('votes.index("no")    ->', votes.index("no"))  # index of first match
    print("len(votes)           ->", len(votes))

    # =======================================================================
    # 5. SORTING AND REVERSING
    # =======================================================================
    section("Sorting")

    scores = [42, 7, 99, 1, 23]
    print("original scores      =", scores)

    # sorted() returns a NEW sorted list and leaves the original untouched.
    print("sorted(scores)       =", sorted(scores))
    print("sorted(..., reverse) =", sorted(scores, reverse=True))
    print("original unchanged   =", scores)

    # .sort() sorts the list IN PLACE and returns None.
    scores.sort()
    print("after scores.sort()  =", scores)

    # Sort by a custom rule with `key`. Here: sort words by their length.
    words = ["search", "ai", "calculator", "go"]
    print("by length            =", sorted(words, key=len))

    # =======================================================================
    # 6. LOOPING OVER A LIST
    # =======================================================================
    # (Section 02 covers loops in depth — here is a first taste.)
    section("Looping")

    for tool in tools:
        print("  available tool:", tool)

    # enumerate() gives you the index AND the value together.
    for index, tool in enumerate(tools):
        print(f"  tool #{index}: {tool}")

    # =======================================================================
    # 7. NESTED LISTS
    # =======================================================================
    section("Nested lists")

    # A list can contain other lists — useful for grids, tables, batches.
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    print("matrix      =", matrix)
    print("matrix[1]   =", matrix[1], "(the middle row)")
    print("matrix[1][2]=", matrix[1][2], "(row 1, column 2)")

    # =======================================================================
    # 8. THE COPY-VS-REFERENCE GOTCHA  (very important!)
    # =======================================================================
    section("Copy vs reference")

    original = ["a", "b", "c"]

    # `=` does NOT copy the list. Both names point to the SAME list object.
    alias = original
    alias.append("d")
    print("after editing 'alias':")
    print("  original =", original, " <- it changed too! (same object)")
    print("  alias    =", alias)

    # To get an INDEPENDENT copy, use .copy() or a full slice [:].
    safe_copy = original.copy()       # or: original[:]
    safe_copy.append("z")
    print("after editing 'safe_copy':")
    print("  original  =", original, " <- untouched")
    print("  safe_copy =", safe_copy)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # steps = []
    # steps.append("think")
    # steps.append("act")
    # steps.append("observe")
    # print("Agent took", len(steps), "steps:", steps)
    # print("Last step was:", steps[-1])


if __name__ == "__main__":
    main()
    your_turn()
