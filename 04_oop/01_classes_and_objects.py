"""
01_classes_and_objects.py — Classes, objects, __init__, methods, and self.

RUN IT:
    python3 04_oop/01_classes_and_objects.py

WHAT YOU WILL LEARN
-------------------
* Defining a class and creating instances of it.
* The __init__ method (the "constructor").
* Instance attributes (data) vs methods (behaviour).
* What `self` actually means.
* Class attributes shared by every instance.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. A MINIMAL CLASS
# ===========================================================================
# `class` defines a blueprint. By convention class names use CapWords.
class Dog:
    """A very simple class with no data of its own yet."""

    def bark(self):
        # `self` is the specific Dog instance this method was called on.
        # EVERY method's first parameter is self — Python passes it for you.
        print("  Woof!")


# ===========================================================================
# 2. A CLASS WITH __init__ (a constructor)
# ===========================================================================
# `__init__` runs automatically when you create an instance. Its job is to set
# up the instance's starting data. The "dunder" (double underscore) name marks
# it as a special method Python calls for you.
class Tool:
    """Represents a single tool an agent can use."""

    def __init__(self, name, description):
        # `self.X = Y` creates an INSTANCE ATTRIBUTE — data stored ON this
        # particular object. Each Tool gets its own name and description.
        self.name = name
        self.description = description
        self.times_used = 0          # starts at 0 for every new Tool

    # A METHOD: a function that belongs to the class and acts on `self`.
    def use(self):
        """Record one use of this tool and report it."""
        self.times_used += 1         # modify this instance's own data
        return f"Used '{self.name}' (total uses: {self.times_used})"

    def summary(self):
        """Return a human-readable description of this tool."""
        return f"{self.name}: {self.description}"


# ===========================================================================
# 3. A SLIGHTLY RICHER CLASS — a tiny Agent
# ===========================================================================
class SimpleAgent:
    """A minimal agent that holds a name, a model, and a memory of messages."""

    # ---- A CLASS ATTRIBUTE ------------------------------------------------
    # Defined directly in the class body (not on self). It is SHARED by every
    # instance — useful for constants and counters across all instances.
    species = "LLM-based agent"
    total_agents_created = 0

    def __init__(self, name, model="gpt-4o-mini"):
        self.name = name                 # instance attribute
        self.model = model               # instance attribute
        self.memory = []                 # each agent gets its OWN empty list

        # Update the shared class attribute. We reference it via the class
        # name to be explicit that it is shared, not per-instance.
        SimpleAgent.total_agents_created += 1

    def remember(self, role, content):
        """Append a message to this agent's memory."""
        self.memory.append({"role": role, "content": content})

    def history_length(self):
        """Return how many messages this agent has stored."""
        return len(self.memory)

    def describe(self):
        """Return a one-line description of this agent."""
        return (
            f"Agent '{self.name}' using {self.model} "
            f"with {self.history_length()} message(s) in memory"
        )


def main() -> None:
    # =======================================================================
    section("Creating instances")
    # Calling the class like a function CREATES an instance (an object).
    rex = Dog()
    fido = Dog()
    print("  rex  is a", type(rex).__name__)
    print("  fido is a", type(fido).__name__)
    print("  rex is fido?", rex is fido, "(two separate objects)")
    rex.bark()        # Python turns this into Dog.bark(rex)

    # =======================================================================
    section("A class with __init__ and methods")
    search = Tool("web_search", "Search the internet for information")
    calc = Tool("calculator", "Evaluate arithmetic expressions")

    # Each instance carries its OWN attribute values.
    print("  search.summary() ->", search.summary())
    print("  calc.summary()   ->", calc.summary())

    # Calling a method that changes the instance's data.
    print(" ", search.use())
    print(" ", search.use())
    print(" ", calc.use())
    print(f"  search was used {search.times_used}x, calc {calc.times_used}x")
    print("  (the two objects have independent `times_used` counters)")

    # =======================================================================
    section("Instance attributes vs class attributes")
    a1 = SimpleAgent("Researcher")
    a2 = SimpleAgent("Coder", model="gpt-4o")

    # Instance attributes differ per object.
    print("  a1.name =", a1.name, "| a1.model =", a1.model)
    print("  a2.name =", a2.name, "| a2.model =", a2.model)

    # The class attribute is shared — same value seen through any instance.
    print("  a1.species =", a1.species)
    print("  a2.species =", a2.species)
    print("  SimpleAgent.total_agents_created =",
          SimpleAgent.total_agents_created)

    # =======================================================================
    section("Methods that read and change instance data")
    a1.remember("user", "Hello")
    a1.remember("assistant", "Hi there!")
    a1.remember("user", "What can you do?")
    print("  a1:", a1.describe())
    print("  a2:", a2.describe(), "(its own separate, empty memory)")

    # =======================================================================
    section("What is `self`?")
    print("""
    `self` is simply the instance the method was called on.
        search.use()   ->  Python runs  Tool.use(search)
    Inside use(), `self` IS `search`. That is how a method knows WHICH
    object's data to read and modify. You never pass `self` yourself —
    Python supplies it automatically.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # class Counter:
    #     def __init__(self):
    #         self.value = 0
    #     def increment(self):
    #         self.value += 1
    #
    # c = Counter()
    # c.increment()
    # c.increment()
    # print("Counter value:", c.value)


if __name__ == "__main__":
    main()
    your_turn()
