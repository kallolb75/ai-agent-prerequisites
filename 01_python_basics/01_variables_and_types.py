"""
01_variables_and_types.py — Variables and Python's core data types.

RUN IT:
    python3 01_python_basics/01_variables_and_types.py

WHAT YOU WILL LEARN
-------------------
* What a variable is and how assignment works.
* Python's four most-used built-in types: str, int, float, bool.
* `None`, the special "no value" object.
* How to inspect a value's type with type().
* How to convert (cast) between types.
"""


def section(title: str) -> None:
    """Print a labelled divider so the output is easy to follow."""
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. VARIABLES
    # =======================================================================
    # A variable is just a NAME that refers to a VALUE.
    # You "assign" a value to a name with the single `=` sign.
    # Python figures out the type automatically — you do not declare it.
    section("Variables")

    agent_name = "Ada"        # the name `agent_name` now refers to the text "Ada"
    step_count = 3            # `step_count` refers to the whole number 3
    temperature = 0.7         # `temperature` refers to the decimal number 0.7

    print("agent_name  =", agent_name)
    print("step_count  =", step_count)
    print("temperature =", temperature)

    # Variables can be REASSIGNED at any time, even to a different type.
    step_count = step_count + 1   # read the old value, add 1, store it back
    print("step_count after +1 =", step_count)

    # =======================================================================
    # 2. THE CORE DATA TYPES
    # =======================================================================
    section("The core data types")

    # --- str: text, written inside single or double quotes -----------------
    a_string = "hello, agent"
    print("str  ->", a_string, "      | type:", type(a_string))

    # --- int: whole numbers, positive or negative, no decimal point --------
    an_integer = 42
    print("int  ->", an_integer, "                | type:", type(an_integer))

    # --- float: numbers WITH a decimal point -------------------------------
    a_float = 3.14159
    print("float->", a_float, "           | type:", type(a_float))

    # --- bool: a truth value, either True or False (note the capital letter)
    a_boolean = True
    print("bool ->", a_boolean, "              | type:", type(a_boolean))

    # =======================================================================
    # 3. None — THE "NO VALUE" OBJECT
    # =======================================================================
    # `None` represents the absence of a value. Functions that don't explicitly
    # return anything return None. Agents use it for "not decided yet".
    section("None")

    chosen_tool = None
    print("chosen_tool =", chosen_tool, "| type:", type(chosen_tool))
    # The correct way to test for None is the `is` operator (not `==`).
    print("Is a tool chosen yet?", chosen_tool is not None)

    # =======================================================================
    # 4. CHECKING TYPES
    # =======================================================================
    section("Checking types")

    # type() returns the type object. isinstance() asks a yes/no question and
    # is what you should use in real code (it also handles subclasses).
    print("type(an_integer) ==", type(an_integer))
    print("isinstance(an_integer, int)   ->", isinstance(an_integer, int))
    print("isinstance(a_string, int)     ->", isinstance(a_string, int))
    # You can check several types at once by passing a tuple:
    print("isinstance(a_float, (int, float)) ->", isinstance(a_float, (int, float)))

    # =======================================================================
    # 5. CONVERTING BETWEEN TYPES (casting)
    # =======================================================================
    # Each type name doubles as a function that converts a value INTO that type.
    section("Type conversion")

    text_number = "100"                # this is a STRING, not a number
    print("text_number       =", text_number, "(a str — cannot do math on it)")

    real_number = int(text_number)     # convert the string into an int
    print("int(text_number)  =", real_number, "(now a real int)")
    print("real_number * 2   =", real_number * 2)

    # Other handy conversions:
    print('float("0.5")   ->', float("0.5"))
    print("str(2026)      ->", str(2026), "(now text — note the quotes if printed alone)")
    print("bool(0)        ->", bool(0), "  (0, '', None, [] are all 'falsy')")
    print("bool(42)       ->", bool(42), "  (any non-empty / non-zero value is 'truthy')")

    # A conversion that CANNOT work raises an error — try int("hello") and see.
    # We handle errors safely in section 05; for now just know it can fail.

    # =======================================================================
    # 6. DYNAMIC TYPING — A WARNING
    # =======================================================================
    section("A common beginner mistake")

    # `+` means "add" for numbers but "join" for strings. Mixing them errors.
    print("3 + 4        =", 3 + 4, "(numeric addition)")
    print('"3" + "4"    =', "3" + "4", '(string joining — gives "34", not 7!)')
    print('To add them numerically: int("3") + int("4") =', int("3") + int("4"))


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment the lines below, predict the output, then run the file.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # budget_text = "10"
    # spent = 3
    # remaining = int(budget_text) - spent
    # print("Remaining budget:", remaining)          # what prints?
    # print("Type of remaining:", type(remaining))   # what type?


if __name__ == "__main__":
    main()
    your_turn()
