"""
01_exceptions.py — Handling errors with try / except / else / finally.

RUN IT:
    python3 05_error_handling/01_exceptions.py

WHAT YOU WILL LEARN
-------------------
* What an exception is and what a traceback shows.
* try / except — catching errors instead of crashing.
* Catching specific exception types (and why bare `except:` is bad).
* Reading the exception object with `as`.
* The `else` and `finally` clauses.
* Raising your own exceptions with `raise`.
* Common built-in exception types you will actually meet.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. WHAT IS AN EXCEPTION?
    # =======================================================================
    # When Python cannot continue, it RAISES an exception. If nothing catches
    # it, the program stops and prints a "traceback". The lines below would
    # each crash the program — that is why they are commented out:
    section("What is an exception?")
    print("  These would each crash the program if run:")
    print("    int('hello')        -> ValueError")
    print("    10 / 0              -> ZeroDivisionError")
    print("    [1, 2, 3][99]       -> IndexError")
    print("    {'a': 1}['missing'] -> KeyError")
    print("    undefined_name      -> NameError")

    # =======================================================================
    # 2. try / except — CATCH THE ERROR INSTEAD OF CRASHING
    # =======================================================================
    section("try / except")

    # Code in `try` is attempted. If it raises an exception, Python jumps
    # straight to a matching `except` block instead of crashing.
    try:
        number = int("not a number")     # this raises ValueError
        print("  this line never runs")
    except ValueError:
        print("  caught a ValueError — the program keeps going")

    print("  ...and execution continues normally after the try/except")

    # =======================================================================
    # 3. CATCH SPECIFIC TYPES — and inspect the error with `as`
    # =======================================================================
    section("Catching specific types")

    def safe_divide(a, b):
        """Divide a by b, handling the divide-by-zero case."""
        try:
            return a / b
        except ZeroDivisionError as error:
            # `as error` binds the exception object so you can read it.
            print(f"  cannot divide {a} by {b}: {error}")
            return None

    print("  safe_divide(10, 2) =", safe_divide(10, 2))
    print("  safe_divide(10, 0) =", safe_divide(10, 0))

    # =======================================================================
    # 4. MULTIPLE except BLOCKS
    # =======================================================================
    # Python checks except blocks top to bottom and uses the FIRST that matches.
    section("Multiple except blocks")

    def lookup(data, key):
        try:
            value = data[key]            # may raise KeyError or TypeError
            return int(value)            # may raise ValueError
        except KeyError:
            return "(no such key)"
        except (TypeError, ValueError) as error:
            # One block can catch SEVERAL types — pass them as a tuple.
            return f"(bad value: {error})"

    sample = {"good": "42", "bad": "oops"}
    print("  lookup(sample, 'good')    =", lookup(sample, "good"))
    print("  lookup(sample, 'missing') =", lookup(sample, "missing"))
    print("  lookup(sample, 'bad')     =", lookup(sample, "bad"))

    # =======================================================================
    # 5. WHY BARE `except:` IS DANGEROUS
    # =======================================================================
    section("Avoid bare except")
    print("""
    A bare `except:` catches EVERYTHING — including typos and bugs you
    actually want to see. It hides problems instead of fixing them.

        BAD : except:               # swallows every error silently
        OK  : except Exception:     # catches normal errors, still broad
        BEST: except ValueError:    # catches exactly what you expect
    """)

    # =======================================================================
    # 6. else AND finally
    # =======================================================================
    # else    : runs ONLY if the try block raised NO exception.
    # finally : runs ALWAYS — success or failure. Use it for cleanup.
    section("else and finally")

    def parse_config(raw):
        try:
            value = int(raw)
        except ValueError:
            print(f"  [except] {raw!r} is not a valid integer")
            return None
        else:
            # No exception happened, so it is safe to use `value`.
            print(f"  [else]   parsed {raw!r} successfully -> {value}")
            return value
        finally:
            # Runs whether we succeeded or failed.
            print("  [finally] parse_config finished cleaning up")

    print("  -- parsing '100':")
    parse_config("100")
    print("  -- parsing 'abc':")
    parse_config("abc")

    # =======================================================================
    # 7. RAISING YOUR OWN EXCEPTIONS
    # =======================================================================
    # Use `raise` to signal a problem yourself. This is how you enforce rules.
    section("Raising exceptions")

    def set_temperature(value):
        if not 0.0 <= value <= 2.0:
            raise ValueError(f"temperature must be 0.0-2.0, got {value}")
        return value

    try:
        set_temperature(5.0)
    except ValueError as error:
        print("  caught our own raised error:", error)

    # =======================================================================
    # 8. A REALISTIC AGENT PATTERN
    # =======================================================================
    # An agent calling a tool must not crash just because one tool failed.
    section("A realistic agent pattern")

    def run_tool_safely(tool_name, func, argument):
        """Run a tool; if it fails, return an error string instead of crashing."""
        try:
            result = func(argument)
            return f"[{tool_name}] OK: {result}"
        except Exception as error:
            # Catch broadly HERE because a tool can fail in many ways, and the
            # agent must keep going. We still report exactly what happened.
            return f"[{tool_name}] FAILED ({type(error).__name__}): {error}"

    def divide_tool(text):
        a, b = text.split("/")
        return int(a) / int(b)

    print(" ", run_tool_safely("divide", divide_tool, "100/4"))
    print(" ", run_tool_safely("divide", divide_tool, "100/0"))
    print(" ", run_tool_safely("divide", divide_tool, "not-valid"))
    print("  the agent survived all three calls")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def to_int(text):
    #     try:
    #         return int(text)
    #     except ValueError:
    #         return 0
    # print(to_int("55"))
    # print(to_int("five"))


if __name__ == "__main__":
    main()
    your_turn()
