"""
02_numbers_and_math.py — Numbers and arithmetic in Python.

RUN IT:
    python3 01_python_basics/02_numbers_and_math.py

WHAT YOU WILL LEARN
-------------------
* The two number types: int and float.
* Every arithmetic operator, including the easy-to-miss ones (// % **).
* Operator precedence (the order Python does the math in).
* Rounding and the round()/abs() built-ins.
* Why floats are sometimes "almost" the right answer.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. THE TWO NUMBER TYPES
    # =======================================================================
    section("int vs float")

    # int  = whole number, unlimited size in Python (no overflow).
    # float= number with a fractional part, stored in 64 bits.
    print("An int:  ", 7,    "->", type(7))
    print("A float: ", 7.0,  "->", type(7.0))
    print("Big int: ", 2 ** 100, "(Python ints never overflow)")

    # =======================================================================
    # 2. THE ARITHMETIC OPERATORS
    # =======================================================================
    section("Arithmetic operators")

    a, b = 17, 5   # assign two variables on one line

    print(f"a = {a}, b = {b}")
    print(f"a + b   = {a + b}   (addition)")
    print(f"a - b   = {a - b}   (subtraction)")
    print(f"a * b   = {a * b}   (multiplication)")
    print(f"a / b   = {a / b}   (TRUE division — ALWAYS returns a float)")
    print(f"a // b  = {a // b}    (FLOOR division — drops the remainder)")
    print(f"a % b   = {a % b}    (MODULO — the remainder of a // b)")
    print(f"a ** b  = {a ** b}  (EXPONENT — a to the power of b)")

    # `//` and `%` are easy to forget but show up everywhere:
    #   - `%` tests "is this number even?":  n % 2 == 0
    #   - `//` splits a total into whole groups.
    print("\nIs 12 even? ", 12 % 2 == 0)
    print("Is 13 even? ", 13 % 2 == 0)

    # =======================================================================
    # 3. OPERATOR PRECEDENCE
    # =======================================================================
    # Python follows normal math rules: ** first, then * / // %, then + -.
    # Use parentheses to make your intent obvious — clarity beats cleverness.
    section("Operator precedence")

    print("2 + 3 * 4      =", 2 + 3 * 4,   "(* happens before +)")
    print("(2 + 3) * 4    =", (2 + 3) * 4, "(parentheses force the addition first)")
    print("2 ** 3 ** 2    =", 2 ** 3 ** 2, "(** is right-to-left: 2 ** 9)")

    # =======================================================================
    # 4. AUGMENTED ASSIGNMENT
    # =======================================================================
    # `x += 1` is shorthand for `x = x + 1`. There is one for every operator.
    section("Augmented assignment")

    total_tokens = 0
    print("start:        total_tokens =", total_tokens)
    total_tokens += 150        # same as: total_tokens = total_tokens + 150
    print("after += 150: total_tokens =", total_tokens)
    total_tokens *= 2          # same as: total_tokens = total_tokens * 2
    print("after *= 2:   total_tokens =", total_tokens)

    # =======================================================================
    # 5. ROUNDING AND OTHER NUMBER BUILT-INS
    # =======================================================================
    section("Rounding and helpers")

    price = 0.123456
    print("round(price, 2) =", round(price, 2), "(round to 2 decimal places)")
    print("abs(-9)         =", abs(-9), "(absolute value — distance from zero)")
    print("min(3, 8, 1)    =", min(3, 8, 1))
    print("max(3, 8, 1)    =", max(3, 8, 1))
    print("pow(2, 10)      =", pow(2, 10), "(same as 2 ** 10)")

    # =======================================================================
    # 6. THE FLOAT PRECISION SURPRISE
    # =======================================================================
    # Computers store floats in binary, which cannot represent every decimal
    # exactly. This is normal and happens in every programming language.
    section("Floating-point precision")

    result = 0.1 + 0.2
    print("0.1 + 0.2          =", result, "  <- not exactly 0.3!")
    print("0.1 + 0.2 == 0.3   ->", 0.1 + 0.2 == 0.3, " (so avoid '==' on floats)")
    # The safe way to compare floats: check they are "close enough".
    import math
    print("math.isclose(0.1 + 0.2, 0.3) ->", math.isclose(0.1 + 0.2, 0.3))

    # A practical agent example: estimating API cost.
    section("Practical example — estimating API cost")
    tokens_used = 1850
    cost_per_1k = 0.00015          # dollars per 1,000 tokens (a cheap model)
    estimated_cost = (tokens_used / 1000) * cost_per_1k
    print(f"{tokens_used} tokens at ${cost_per_1k}/1k = ${round(estimated_cost, 6)}")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # minutes = 200
    # hours = minutes // 60          # how many whole hours?
    # leftover = minutes % 60        # how many leftover minutes?
    # print(f"{minutes} minutes is {hours}h {leftover}m")


if __name__ == "__main__":
    main()
    your_turn()
