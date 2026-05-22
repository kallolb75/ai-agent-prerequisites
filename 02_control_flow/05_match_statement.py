"""
05_match_statement.py — Multi-way branching with match / case (Python 3.10+).

RUN IT:
    python3 02_control_flow/05_match_statement.py

WHAT YOU WILL LEARN
-------------------
* The match / case statement — a clean alternative to long if/elif chains.
* Matching literal values, with a wildcard default.
* Combining patterns with `|` (or).
* Matching the SHAPE of dictionaries — handy for routing agent tool calls.

match/case requires Python 3.10 or newer. This repo targets 3.12, so you are fine.
If you ever need to support older Python, use if/elif instead.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def describe_with_if(command: str) -> str:
    """The SAME logic written as an if/elif chain, for comparison."""
    if command == "start":
        return "Starting the agent."
    elif command == "stop":
        return "Stopping the agent."
    elif command == "status":
        return "Reporting status."
    else:
        return "Unknown command."


def describe_with_match(command: str) -> str:
    """The same logic written with match/case — flatter and easier to scan."""
    match command:
        case "start":
            return "Starting the agent."
        case "stop":
            return "Stopping the agent."
        case "status":
            return "Reporting status."
        case _:                       # `_` is the wildcard — matches anything
            return "Unknown command."


def route_tool_call(tool_call: dict) -> str:
    """
    Match on the SHAPE and CONTENT of a dictionary.

    This is the killer feature for agents: an LLM hands you a dict describing
    a tool call, and match/case can pick it apart and route it cleanly.
    """
    match tool_call:
        # Match a dict that has a "name" of "search" and capture its "query".
        case {"name": "search", "query": query}:
            return f"Running a web search for: {query!r}"

        # Match a calculator call and capture the expression.
        case {"name": "calculator", "expression": expr}:
            return f"Evaluating the expression: {expr}"

        # Match ANY dict that at least has a "name" key (capture the name).
        case {"name": name}:
            return f"Unknown tool: {name!r}"

        # Fallback for anything that is not even a dict with a name.
        case _:
            return "Malformed tool call."


def main() -> None:
    # =======================================================================
    # 1. if/elif vs match/case — SAME RESULT
    # =======================================================================
    section("if/elif vs match/case")

    for cmd in ["start", "stop", "status", "explode"]:
        with_if = describe_with_if(cmd)
        with_match = describe_with_match(cmd)
        # Both approaches produce identical output.
        same = "(identical)" if with_if == with_match else "(DIFFERENT!)"
        print(f"  {cmd:<8} -> {with_match}  {same}")

    # =======================================================================
    # 2. COMBINING PATTERNS WITH | (or)
    # =======================================================================
    section("Combining patterns with |")

    def classify_http_status(code: int) -> str:
        match code:
            case 200 | 201 | 204:
                return "Success"
            case 400 | 401 | 403 | 404:
                return "Client error (your request was wrong)"
            case 500 | 502 | 503:
                return "Server error (the server failed)"
            case _:
                return "Other"

    for code in [200, 404, 503, 302]:
        print(f"  HTTP {code} -> {classify_http_status(code)}")

    # =======================================================================
    # 3. MATCHING ON DICTIONARY SHAPE — ROUTING TOOL CALLS
    # =======================================================================
    section("Routing agent tool calls by shape")

    example_calls = [
        {"name": "search", "query": "weather in Tokyo"},
        {"name": "calculator", "expression": "2 + 2 * 10"},
        {"name": "send_email", "to": "x@example.com"},   # has a name but no special case
        {"oops": "no name here"},                        # malformed
    ]

    for call in example_calls:
        print(f"  {call}")
        print(f"     -> {route_tool_call(call)}")

    # =======================================================================
    # 4. GUARDS — ADD AN EXTRA CONDITION TO A case
    # =======================================================================
    # An `if` after a pattern is a "guard": the case matches only if the
    # pattern fits AND the guard is True.
    section("Guards (case ... if ...)")

    def temperature_label(temp: float) -> str:
        match temp:
            case t if t < 0.3:
                return "very focused / deterministic"
            case t if t < 0.8:
                return "balanced"
            case _:
                return "very creative / random"

    for t in [0.1, 0.5, 1.2]:
        print(f"  temperature {t} -> {temperature_label(t)}")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def day_type(day: str) -> str:
    #     match day.lower():
    #         case "saturday" | "sunday":
    #             return "weekend"
    #         case _:
    #             return "weekday"
    # print(day_type("Saturday"))
    # print(day_type("Tuesday"))


if __name__ == "__main__":
    main()
    your_turn()
