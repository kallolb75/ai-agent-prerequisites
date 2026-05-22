"""
04_scope_and_closures.py — Where variables live, and closures.

RUN IT:
    python3 03_functions/04_scope_and_closures.py

WHAT YOU WILL LEARN
-------------------
* Local scope vs global scope.
* The LEGB rule for how Python resolves a name.
* The `global` and `nonlocal` keywords (and why to avoid `global`).
* Closures — a function that "remembers" values from where it was created.

WHY THIS MATTERS FOR AGENTS
---------------------------
Closures let you build small, configured functions on the fly — for example a
tool function that has its API key "baked in" without using a global variable.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. LOCAL SCOPE
    # =======================================================================
    # A variable created INSIDE a function exists only inside that function.
    # When the function returns, its local variables are gone.
    section("Local scope")

    def make_secret():
        secret = "I exist only inside make_secret"   # a LOCAL variable
        print("  inside the function:", secret)

    make_secret()
    # print(secret)   # <- would raise NameError: `secret` is not visible here
    print("  outside the function: `secret` does not exist here")

    # =======================================================================
    # 2. GLOBAL SCOPE (reading is fine)
    # =======================================================================
    # A variable defined at the top level of a module is "global". Functions
    # can READ globals freely.
    section("Reading a global")

    def show_model():
        # `MODEL_NAME` is defined at module level (bottom of this file region).
        print("  the global MODEL_NAME is:", MODEL_NAME)

    show_model()

    # =======================================================================
    # 3. THE LEGB RULE
    # =======================================================================
    # To resolve a name, Python searches these scopes IN ORDER:
    #   L - Local      (inside the current function)
    #   E - Enclosing  (any function that wraps this one)
    #   G - Global     (the module level)
    #   B - Built-in   (print, len, range, ...)
    section("The LEGB rule")

    name = "global-level name"          # G

    def outer():
        name = "enclosing-level name"   # E (relative to inner)

        def inner():
            name = "local-level name"   # L
            print("  inner sees:", name)   # finds L first

        inner()
        print("  outer sees:", name)       # finds E (its own local)

    outer()
    print("  module sees:", name)          # finds G

    # =======================================================================
    # 4. ASSIGNING TO A GLOBAL — needs the `global` keyword
    # =======================================================================
    # By default, ASSIGNING to a name inside a function creates a NEW local.
    # To reassign a global, you must declare `global`. This is generally
    # discouraged — prefer returning values — but you should recognise it.
    section("The `global` keyword (use sparingly)")

    print("  call_count before:", call_count)

    def record_call():
        global call_count        # "I mean the module-level call_count"
        call_count += 1

    record_call()
    record_call()
    print("  call_count after 2 calls:", call_count)
    print("  (Prefer returning values over mutating globals.)")

    # =======================================================================
    # 5. CLOSURES
    # =======================================================================
    # A closure is a function returned by another function that REMEMBERS the
    # variables from the enclosing function — even after that function returned.
    section("Closures")

    def make_multiplier(factor):
        """Return a NEW function that multiplies its input by `factor`."""
        def multiplier(x):
            # `factor` is "captured" from the enclosing scope.
            return x * factor
        return multiplier

    times3 = make_multiplier(3)     # a function that multiplies by 3
    times10 = make_multiplier(10)   # a separate function that multiplies by 10

    print("  times3(5)  =", times3(5))    # 15
    print("  times10(5) =", times10(5))   # 50
    print("  each closure kept its own `factor`")

    # =======================================================================
    # 6. A PRACTICAL CLOSURE — a configured tool
    # =======================================================================
    # Bake configuration into a function instead of using a global.
    section("Practical closure — a configured greeter tool")

    def make_greeter(language):
        greetings = {"en": "Hello", "es": "Hola", "fr": "Bonjour"}
        word = greetings.get(language, "Hello")

        def greet(name):
            return f"{word}, {name}!"
        return greet

    greet_es = make_greeter("es")
    greet_fr = make_greeter("fr")
    print(" ", greet_es("Ada"))
    print(" ", greet_fr("Ada"))

    # =======================================================================
    # 7. nonlocal — a closure that has STATE
    # =======================================================================
    # `nonlocal` lets an inner function REASSIGN a variable from its enclosing
    # function. Here it builds a simple counter.
    section("nonlocal — a stateful counter")

    def make_counter():
        count = 0

        def increment():
            nonlocal count       # "modify the enclosing `count`, not a new local"
            count += 1
            return count
        return increment

    next_id = make_counter()
    print("  next_id() ->", next_id())
    print("  next_id() ->", next_id())
    print("  next_id() ->", next_id())


# These two names live at MODULE level (global scope).
MODEL_NAME = "gpt-4o-mini"
call_count = 0


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def make_adder(n):
    #     return lambda x: x + n
    # add5 = make_adder(5)
    # print(add5(10))    # what prints?


if __name__ == "__main__":
    main()
    your_turn()
