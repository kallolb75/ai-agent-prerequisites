"""
02_inheritance.py — Inheritance, super(), overriding, and polymorphism.

RUN IT:
    python3 04_oop/02_inheritance.py

WHAT YOU WILL LEARN
-------------------
* Defining a subclass that inherits from a parent class.
* Calling the parent's __init__ with super().
* Overriding methods to specialise behaviour.
* Polymorphism — treating different classes through one shared interface.
* The "base class" pattern used for agent tools.
"""

from abc import ABC, abstractmethod


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. A PARENT CLASS AND A SUBCLASS
# ===========================================================================
# `Animal` is the parent (also called "base" or "superclass").
class Animal:
    """A generic animal."""

    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"{self.name} is an animal"

    def speak(self):
        return "(some generic sound)"


# `Dog(Animal)` means Dog INHERITS everything from Animal: its __init__,
# its describe() method, its speak() method — all for free.
class Dog(Animal):
    """A dog IS-A animal, so it inherits from Animal."""

    # OVERRIDE: redefine speak() to specialise it for dogs.
    def speak(self):
        return "Woof!"


class Cat(Animal):
    """A cat IS-A animal too."""

    def speak(self):
        return "Meow!"


# ===========================================================================
# 2. EXTENDING __init__ WITH super()
# ===========================================================================
# When a subclass needs its own __init__ but still wants the parent's setup,
# it calls super().__init__(...) to run the parent's constructor first.
class Robot(Animal):
    """A robot that also tracks a battery level."""

    def __init__(self, name, battery):
        super().__init__(name)        # run Animal.__init__ -> sets self.name
        self.battery = battery        # then add Robot-specific data

    def speak(self):
        return f"Beep boop (battery {self.battery}%)"

    def describe(self):
        # You can also call the parent's version and build on it.
        base = super().describe()
        return f"{base} — actually, a robot"


# ===========================================================================
# 3. A BASE CLASS FOR AGENT TOOLS  (the real-world pattern)
# ===========================================================================
# `ABC` = Abstract Base Class. An `@abstractmethod` MUST be implemented by any
# subclass — Python refuses to create an instance of a subclass that forgot.
# This guarantees every tool has a consistent interface the agent can rely on.
class BaseTool(ABC):
    """The contract every tool must follow."""

    def __init__(self, name, description):
        self.name = name
        self.description = description

    @abstractmethod
    def run(self, query: str) -> str:
        """Every concrete tool MUST define how it runs."""
        ...

    def info(self) -> str:
        """A normal (non-abstract) method shared by all tools."""
        return f"[{self.name}] {self.description}"


class CalculatorTool(BaseTool):
    """A tool that evaluates simple arithmetic."""

    def __init__(self):
        super().__init__("calculator", "Evaluate an arithmetic expression")

    def run(self, query: str) -> str:
        # NOTE: eval() is used here ONLY for a tiny self-contained demo.
        # Never run eval() on untrusted input in real code (section 07/09
        # discuss safer approaches).
        try:
            return f"Result: {eval(query, {'__builtins__': {}}, {})}"
        except Exception as error:
            return f"Could not evaluate {query!r}: {error}"


class EchoTool(BaseTool):
    """A trivial tool that echoes its input back, uppercased."""

    def __init__(self):
        super().__init__("echo", "Repeat the input in uppercase")

    def run(self, query: str) -> str:
        return f"ECHO: {query.upper()}"


def main() -> None:
    # =======================================================================
    section("Inheritance basics")
    generic = Animal("Creature")
    rex = Dog("Rex")
    felix = Cat("Felix")

    # describe() was inherited from Animal — Dog/Cat did not redefine it.
    print(" ", rex.describe())
    print(" ", felix.describe())

    # speak() was OVERRIDDEN in each subclass.
    print("  Animal says:", generic.speak())
    print("  Dog    says:", rex.speak())
    print("  Cat    says:", felix.speak())

    # `isinstance` understands the family tree.
    print("  is rex a Dog?    ", isinstance(rex, Dog))
    print("  is rex an Animal?", isinstance(rex, Animal), "(yes — Dog IS-A Animal)")

    # =======================================================================
    section("Extending __init__ with super()")
    robo = Robot("R2", battery=87)
    print("  robo.name   =", robo.name, "(set by Animal.__init__ via super())")
    print("  robo.battery=", robo.battery, "(set by Robot.__init__)")
    print(" ", robo.describe())
    print(" ", robo.speak())

    # =======================================================================
    section("Polymorphism — one interface, many types")
    # The SAME loop works on any Animal subclass, because they all have speak().
    # That is polymorphism: code written against the parent works for children.
    zoo = [Dog("Buddy"), Cat("Whiskers"), Robot("C3", 50), Dog("Max")]
    for animal in zoo:
        print(f"  {animal.name:<10} -> {animal.speak()}")

    # =======================================================================
    section("A base class for agent tools")
    tools = [CalculatorTool(), EchoTool()]

    # The agent does not care WHICH concrete tool it has — it only relies on
    # the shared interface (`info` and `run`) promised by BaseTool.
    for tool in tools:
        print(" ", tool.info())

    print("\n  Running each tool:")
    print("   ", tools[0].run("2 + 3 * 4"))
    print("   ", tools[1].run("hello agent"))

    # Trying to instantiate the abstract base directly fails on purpose:
    try:
        BaseTool("broken", "should not work")        # type: ignore[abstract]
    except TypeError as error:
        print("\n  Creating BaseTool() directly fails — as intended:")
        print("   ", error)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # class Vehicle:
    #     def __init__(self, wheels):
    #         self.wheels = wheels
    # class Car(Vehicle):
    #     def __init__(self):
    #         super().__init__(wheels=4)
    # print("A car has", Car().wheels, "wheels")


if __name__ == "__main__":
    main()
    your_turn()
