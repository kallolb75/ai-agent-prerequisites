"""
01_if_statements.py — Making decisions with if / elif / else.

RUN IT:
    python3 02_control_flow/01_if_statements.py

WHAT YOU WILL LEARN
-------------------
* if / elif / else — choosing which code runs.
* Comparison operators (== != < > <= >=).
* Boolean operators (and, or, not).
* "Truthiness" — how non-bool values behave in a condition.
* The conditional (ternary) expression.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. A BASIC if STATEMENT
    # =======================================================================
    # `if` runs the indented block ONLY when the condition is True.
    section("Basic if")

    temperature = 0.9
    if temperature > 0.7:
        # This line is indented, so it belongs to the `if`.
        print("High temperature: the model will be creative/random.")

    # =======================================================================
    # 2. if / else
    # =======================================================================
    # `else` runs when the `if` condition was False.
    section("if / else")

    api_key = ""          # pretend the user forgot to set their key
    if api_key:
        # A non-empty string is "truthy", so this branch would run if set.
        print("API key found — ready to call the LLM.")
    else:
        print("No API key — running in demo mode instead.")

    # =======================================================================
    # 3. if / elif / else — MULTIPLE BRANCHES
    # =======================================================================
    # Python checks each condition top to bottom and runs the FIRST that is
    # True, then skips the rest. `elif` = "else if".
    section("if / elif / else")

    score = 73

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"A score of {score} earns grade {grade}")

    # =======================================================================
    # 4. COMPARISON OPERATORS
    # =======================================================================
    # Each of these produces a bool (True or False).
    section("Comparison operators")

    print("5 == 5  ->", 5 == 5, "  (equal to)")
    print("5 != 3  ->", 5 != 3, "  (not equal to)")
    print("5 <  3  ->", 5 < 3)
    print("5 >  3  ->", 5 > 3)
    print("5 <= 5  ->", 5 <= 5, "  (less than OR equal)")
    print("5 >= 6  ->", 5 >= 6)

    # NOTE: `=` assigns a value. `==` compares two values. Do not mix them up.

    # Python even allows "chained" comparisons, just like in mathematics.
    age = 25
    print("18 <= age < 65 ->", 18 <= age < 65, "(chained comparison)")

    # =======================================================================
    # 5. BOOLEAN OPERATORS — and / or / not
    # =======================================================================
    section("Boolean operators")

    has_key = True
    has_internet = False

    # `and` -> True only if BOTH sides are True.
    print("has_key and has_internet ->", has_key and has_internet)
    # `or` -> True if AT LEAST ONE side is True.
    print("has_key or has_internet  ->", has_key or has_internet)
    # `not` -> flips a bool.
    print("not has_internet         ->", not has_internet)

    # Combine them to express real rules.
    if has_key and has_internet:
        print("Can make a live API call.")
    else:
        print("Cannot make a live API call (missing key or internet).")

    # =======================================================================
    # 6. TRUTHINESS — non-bool values in a condition
    # =======================================================================
    # Python treats some values as False even though they are not the bool False.
    # FALSY values:  False, None, 0, 0.0, "" (empty str), [] {} () set()
    # TRUTHY values: everything else.
    section("Truthiness")

    results = []          # an empty list
    if results:
        print("Got results.")
    else:
        print("Empty list is falsy -> no results to show.")

    # This is why Python code often reads naturally:
    name = "Ada"
    if name:               # "if the name is not empty"
        print(f"Hello, {name}!")

    # =======================================================================
    # 7. THE CONDITIONAL (TERNARY) EXPRESSION
    # =======================================================================
    # A compact way to pick one of two values on a single line.
    # Form:  VALUE_IF_TRUE  if  CONDITION  else  VALUE_IF_FALSE
    section("Conditional expression")

    token_count = 1500
    status = "long" if token_count > 1000 else "short"
    print(f"{token_count} tokens -> this prompt is '{status}'")

    # =======================================================================
    # 8. NESTED ifs AND A MINI AGENT DECISION
    # =======================================================================
    section("A mini agent decision")

    user_message = "please search for the weather in Tokyo"
    user_message_lower = user_message.lower()

    if "search" in user_message_lower or "find" in user_message_lower:
        action = "USE TOOL: web_search"
    elif "calculate" in user_message_lower or "math" in user_message_lower:
        action = "USE TOOL: calculator"
    else:
        action = "ANSWER DIRECTLY"

    print(f"User said: {user_message!r}")
    print(f"Agent decision -> {action}")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # retries = 3
    # max_retries = 3
    # if retries >= max_retries:
    #     print("Giving up — too many retries.")
    # else:
    #     print("Trying again...")


if __name__ == "__main__":
    main()
    your_turn()
