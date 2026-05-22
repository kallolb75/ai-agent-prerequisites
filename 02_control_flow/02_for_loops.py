"""
02_for_loops.py — Repeating work with for loops.

RUN IT:
    python3 02_control_flow/02_for_loops.py

WHAT YOU WILL LEARN
-------------------
* Looping over lists, strings, and dictionaries.
* range() — looping a fixed number of times.
* enumerate() — getting index + value together.
* zip() — looping over two sequences in parallel.
* break, continue, and the loop's else clause.
* Nested loops.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. LOOPING OVER A LIST
    # =======================================================================
    # A `for` loop runs its indented block ONCE for each item in a sequence.
    # The loop variable (`tool` here) takes each value in turn.
    section("Looping over a list")

    tools = ["search", "calculator", "summarise"]
    for tool in tools:
        print("  available tool:", tool)

    # =======================================================================
    # 2. LOOPING OVER A STRING
    # =======================================================================
    # A string is a sequence of characters, so you can loop over it directly.
    section("Looping over a string")

    for char in "AI":
        print("  character:", char)

    # =======================================================================
    # 3. range() — LOOP A FIXED NUMBER OF TIMES
    # =======================================================================
    # range(stop)         -> 0, 1, ..., stop-1
    # range(start, stop)  -> start, ..., stop-1
    # range(start, stop, step)
    section("range()")

    print("range(5):", end=" ")
    for i in range(5):
        print(i, end=" ")
    print()  # newline

    print("range(2, 8):", end=" ")
    for i in range(2, 8):
        print(i, end=" ")
    print()

    print("range(0, 20, 5):", end=" ")
    for i in range(0, 20, 5):
        print(i, end=" ")
    print()

    # A very common agent pattern: "try at most N times".
    max_attempts = 3
    for attempt in range(1, max_attempts + 1):
        print(f"  attempt {attempt} of {max_attempts}")

    # =======================================================================
    # 4. enumerate() — INDEX + VALUE TOGETHER
    # =======================================================================
    # Better than manually tracking a counter variable.
    section("enumerate()")

    for index, tool in enumerate(tools):
        print(f"  tool #{index}: {tool}")

    # You can choose the starting number for the index.
    for number, tool in enumerate(tools, start=1):
        print(f"  step {number}. {tool}")

    # =======================================================================
    # 5. zip() — LOOP OVER TWO SEQUENCES AT ONCE
    # =======================================================================
    section("zip()")

    names = ["search", "calc", "summary"]
    costs = [0.01, 0.00, 0.02]
    for name, cost in zip(names, costs):
        print(f"  tool {name:<8} costs ${cost}")

    # =======================================================================
    # 6. LOOPING OVER A DICTIONARY
    # =======================================================================
    section("Looping over a dictionary")

    usage = {"prompt_tokens": 12, "completion_tokens": 8}
    for key, value in usage.items():
        print(f"  {key} = {value}")

    # =======================================================================
    # 7. break — STOP THE LOOP EARLY
    # =======================================================================
    section("break")

    numbers = [4, 8, 15, 16, 23, 42]
    for n in numbers:
        if n > 15:
            print(f"  found {n} (> 15) — stopping the loop with break")
            break
        print(f"  checking {n}...")

    # =======================================================================
    # 8. continue — SKIP TO THE NEXT ITERATION
    # =======================================================================
    section("continue")

    for n in range(1, 11):
        if n % 2 == 0:
            continue          # skip the rest of THIS iteration for even numbers
        print(f"  odd number: {n}")

    # =======================================================================
    # 9. THE for ... else CLAUSE
    # =======================================================================
    # An `else` attached to a loop runs ONLY if the loop finished WITHOUT
    # hitting a `break`. Useful for "search and report not found".
    section("for ... else")

    target = "translate"
    for tool in tools:
        if tool == target:
            print(f"  found {target}!")
            break
    else:
        # We get here only because no `break` happened.
        print(f"  {target} is not in the tool list.")

    # =======================================================================
    # 10. NESTED LOOPS
    # =======================================================================
    section("Nested loops")

    for row in range(1, 4):
        for col in range(1, 4):
            # The inner loop runs fully for each step of the outer loop.
            print(f"  ({row},{col})", end="")
        print()  # newline after each row

    # =======================================================================
    # 11. ACCUMULATING A RESULT
    # =======================================================================
    # A classic loop job: start with an empty total and build it up.
    section("Accumulating a result")

    token_counts = [120, 80, 200, 50]
    total = 0
    for count in token_counts:
        total += count
    print(f"Total tokens across {len(token_counts)} calls: {total}")
    # (Python also has sum() built in: sum(token_counts) does the same thing.)
    print("Using the built-in sum():", sum(token_counts))


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # words = ["build", "an", "ai", "agent"]
    # longest = ""
    # for word in words:
    #     if len(word) > len(longest):
    #         longest = word
    # print("Longest word:", longest)


if __name__ == "__main__":
    main()
    your_turn()
