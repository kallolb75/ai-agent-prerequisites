"""
04_properties.py — Computed attributes and validation with @property.

RUN IT:
    python3 04_oop/04_properties.py

WHAT YOU WILL LEARN
-------------------
* @property — make a method LOOK like a simple attribute.
* Read-only (computed) properties.
* Setter properties that VALIDATE a value before storing it.
* The convention of a leading underscore for "internal" attributes.

WHY THIS MATTERS FOR AGENTS
---------------------------
You often want an attribute that is computed on the fly (an agent's
`message_count`) or one that rejects bad values (a `temperature` must be
between 0 and 2). Properties give you that without changing how callers use it.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. THE PROBLEM PROPERTIES SOLVE
# ===========================================================================
# A plain attribute cannot validate or compute anything:
class NaiveConfig:
    def __init__(self, temperature):
        self.temperature = temperature   # accepts ANY value — even nonsense


# ===========================================================================
# 2. A READ-ONLY (COMPUTED) PROPERTY
# ===========================================================================
# A method decorated with @property is accessed WITHOUT parentheses, exactly
# like an attribute. Here `full_name` is computed from other attributes each
# time it is read, so it never goes stale.
class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        """Computed on access — combines first and last."""
        return f"{self.first} {self.last}"


# ===========================================================================
# 3. A PROPERTY WITH VALIDATION (getter + setter)
# ===========================================================================
# Pattern:
#   * Store the real value in a "private" attribute named with a leading _.
#   * Expose a @property getter to read it.
#   * Expose a matching @<name>.setter to validate before writing.
class LLMConfig:
    """Holds LLM settings, with validation on temperature."""

    def __init__(self, model, temperature=0.7):
        self.model = model               # a normal, unvalidated attribute
        # Assigning here goes THROUGH the setter below, so the initial value
        # is validated too.
        self.temperature = temperature

    @property
    def temperature(self):
        """The getter — runs when you READ config.temperature."""
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        """The setter — runs when you ASSIGN config.temperature = X."""
        if not isinstance(value, (int, float)):
            raise TypeError("temperature must be a number")
        if not 0.0 <= value <= 2.0:
            raise ValueError(f"temperature must be 0.0-2.0, got {value}")
        # Store the validated value in the "private" backing attribute.
        self._temperature = float(value)


# ===========================================================================
# 4. A REALISTIC AGENT EXAMPLE
# ===========================================================================
class AgentMemory:
    """Stores messages; exposes computed, read-only stats as properties."""

    def __init__(self):
        self._messages = []

    def add(self, role, content):
        self._messages.append({"role": role, "content": content})

    @property
    def message_count(self):
        """How many messages are stored (computed, always current)."""
        return len(self._messages)

    @property
    def is_empty(self):
        """True when there are no messages yet."""
        return self.message_count == 0

    @property
    def last_message(self):
        """The most recent message, or None if memory is empty."""
        return self._messages[-1] if self._messages else None

    @property
    def total_characters(self):
        """Total characters across all message contents."""
        return sum(len(m["content"]) for m in self._messages)


def main() -> None:
    # =======================================================================
    section("The problem: a plain attribute cannot validate")
    bad = NaiveConfig(temperature=999)        # nonsense, but accepted silently
    print("  NaiveConfig accepted temperature =", bad.temperature, "(bad!)")

    # =======================================================================
    section("A read-only computed property")
    person = Person("Ada", "Lovelace")
    # Accessed like an attribute — NO parentheses, even though it is a method.
    print("  person.full_name ->", person.full_name)
    # Changing the inputs changes the computed value automatically.
    person.last = "Byron"
    print("  after changing .last, full_name ->", person.full_name)
    # It is read-only: assigning to it raises an error.
    try:
        person.full_name = "Someone Else"
    except AttributeError as error:
        print("  assigning to full_name fails:", error)

    # =======================================================================
    section("A property with validation")
    config = LLMConfig("gpt-4o-mini", temperature=0.5)
    print("  initial temperature:", config.temperature)

    # A valid update goes through fine.
    config.temperature = 1.2
    print("  updated temperature:", config.temperature)

    # Invalid updates are rejected by the setter.
    for bad_value in [5.0, -1, "hot"]:
        try:
            config.temperature = bad_value
        except (ValueError, TypeError) as error:
            print(f"  rejected temperature={bad_value!r}: {error}")

    # =======================================================================
    section("A realistic agent example")
    memory = AgentMemory()
    print("  is_empty?      ", memory.is_empty)

    memory.add("user", "What is an AI agent?")
    memory.add("assistant", "A system that pursues goals using tools.")

    print("  message_count: ", memory.message_count)
    print("  is_empty?      ", memory.is_empty)
    print("  last_message:  ", memory.last_message)
    print("  total_chars:   ", memory.total_characters)
    print("  (all four are computed on demand — never stale)")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # class Circle:
    #     def __init__(self, radius):
    #         self.radius = radius
    #     @property
    #     def area(self):
    #         return 3.14159 * self.radius ** 2
    # c = Circle(10)
    # print("Area:", c.area)


if __name__ == "__main__":
    main()
    your_turn()
