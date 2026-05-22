"""
05_dataclasses.py — @dataclass: classes for holding data, with far less code.

RUN IT:
    python3 04_oop/05_dataclasses.py

WHAT YOU WILL LEARN
-------------------
* Why @dataclass exists — it removes boilerplate.
* Default values and the default_factory for mutable defaults.
* Free __init__, __repr__, and __eq__.
* Frozen (immutable) dataclasses.
* A __post_init__ hook for validation.

WHY THIS MATTERS FOR AGENTS
---------------------------
Agents are full of small "data holder" objects: a ToolResult, an AgentStep, a
Message. @dataclass lets you define each in a few clean lines.
"""

from dataclasses import dataclass, field


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. THE BOILERPLATE @dataclass REMOVES
# ===========================================================================
# Without @dataclass, a simple data holder needs all of this written by hand:
class ManualPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"ManualPoint(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, ManualPoint):
            return NotImplemented
        return self.x == other.x and self.y == other.y


# ===========================================================================
# 2. THE SAME THING WITH @dataclass
# ===========================================================================
# Just list the fields with type hints. @dataclass auto-generates __init__,
# __repr__, and __eq__ for you.
@dataclass
class Point:
    x: int
    y: int


# ===========================================================================
# 3. DEFAULT VALUES
# ===========================================================================
# Fields can have defaults, just like function parameters. Fields WITH a
# default must come after fields WITHOUT one.
@dataclass
class LLMSettings:
    model: str                          # required
    temperature: float = 0.7            # optional, defaults to 0.7
    max_tokens: int = 256               # optional
    stream: bool = False                # optional


# ===========================================================================
# 4. MUTABLE DEFAULTS NEED default_factory
# ===========================================================================
# Just like the mutable-default trap in functions (section 03), you CANNOT
# write `tags: list = []`. Use field(default_factory=list) instead — it makes
# a FRESH list for every instance.
@dataclass
class ToolResult:
    tool_name: str
    output: str
    success: bool = True
    tags: list[str] = field(default_factory=list)     # fresh list each time


# ===========================================================================
# 5. A FROZEN (IMMUTABLE) DATACLASS
# ===========================================================================
# `frozen=True` makes instances read-only after creation — attempts to change
# a field raise an error. Great for values that should never change, like a
# recorded message in a conversation log.
@dataclass(frozen=True)
class Message:
    role: str
    content: str


# ===========================================================================
# 6. VALIDATION WITH __post_init__
# ===========================================================================
# __post_init__ runs automatically right AFTER the generated __init__.
# It is the natural place to validate or normalise field values.
@dataclass
class AgentStep:
    step_number: int
    thought: str
    action: str

    def __post_init__(self):
        if self.step_number < 1:
            raise ValueError("step_number must be 1 or greater")
        # You can also normalise data here.
        self.action = self.action.strip().lower()


def main() -> None:
    # =======================================================================
    section("Manual class vs @dataclass — same behaviour")
    manual = ManualPoint(1, 2)
    auto = Point(1, 2)
    print("  ManualPoint repr:", repr(manual))
    print("  Point repr      :", repr(auto), "(auto-generated!)")
    print("  Point(1,2) == Point(1,2) ?", Point(1, 2) == Point(1, 2),
          "(auto __eq__)")

    # =======================================================================
    section("Default values")
    s1 = LLMSettings("gpt-4o-mini")                       # all defaults
    s2 = LLMSettings("gpt-4o", temperature=0.2, stream=True)
    print("  s1:", s1)
    print("  s2:", s2)

    # =======================================================================
    section("Mutable defaults with default_factory")
    r1 = ToolResult("search", "found 3 results")
    r2 = ToolResult("calc", "42")
    r1.tags.append("web")                  # only affects r1
    print("  r1:", r1)
    print("  r2:", r2, "(its tags list is independent — empty)")

    # =======================================================================
    section("Frozen (immutable) dataclass")
    msg = Message("user", "Hello!")
    print("  msg:", msg)
    try:
        msg.content = "changed"            # not allowed on a frozen dataclass
    except Exception as error:
        print("  attempting to modify a frozen Message fails:")
        print("   ", type(error).__name__, "-", error)

    # =======================================================================
    section("Validation with __post_init__")
    good = AgentStep(1, "I should search the web", "  SEARCH  ")
    print("  valid step:", good, "(note: action was normalised to lowercase)")
    try:
        AgentStep(0, "bad step", "noop")
    except ValueError as error:
        print("  invalid step rejected:", error)

    # =======================================================================
    section("When to use @dataclass")
    print("""
    USE @dataclass when a class mostly just HOLDS DATA:
        ToolResult, Message, AgentStep, SearchHit, Config ...
    Write a regular class when behaviour (methods) is the main point:
        Agent, ToolRegistry, HTTPClient ...
    @dataclass = less boilerplate, fewer bugs, clearer intent.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # @dataclass
    # class Book:
    #     title: str
    #     pages: int
    #     read: bool = False
    # b = Book("Build an AI Agent", 300)
    # print(b)


if __name__ == "__main__":
    main()
    your_turn()
