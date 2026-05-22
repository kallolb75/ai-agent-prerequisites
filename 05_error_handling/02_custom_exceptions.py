"""
02_custom_exceptions.py — Defining your own exception classes.

RUN IT:
    python3 05_error_handling/02_custom_exceptions.py

WHAT YOU WILL LEARN
-------------------
* Why a custom exception beats a generic one.
* Creating an exception class by inheriting from Exception.
* Adding extra data to an exception.
* Building an "exception hierarchy" so callers can catch broadly or narrowly.
* Re-raising and exception chaining with `raise ... from ...`.

This file combines section 04 (classes/inheritance) with section 05 (exceptions).
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. A CUSTOM EXCEPTION IS JUST A CLASS
# ===========================================================================
# To make your own exception, define a class that inherits from `Exception`.
# That is the entire requirement. A docstring is enough of a body.
class AgentError(Exception):
    """Base class for every error this 'agent' can raise."""


# ===========================================================================
# 2. AN EXCEPTION HIERARCHY
# ===========================================================================
# By making several specific errors inherit from AgentError, a caller can:
#   * catch ToolNotFoundError   -> handle that one precise problem, OR
#   * catch AgentError          -> handle ANY agent-related problem at once.
# This is the same inheritance idea from section 04, applied to errors.
class ToolNotFoundError(AgentError):
    """Raised when an agent is asked to use a tool that does not exist."""


class ToolExecutionError(AgentError):
    """Raised when a tool exists but fails while running."""

    def __init__(self, tool_name, original_error):
        # An exception can carry extra structured data — very useful for
        # logging and for deciding how to recover.
        self.tool_name = tool_name
        self.original_error = original_error
        # Call Exception.__init__ to set the human-readable message.
        super().__init__(
            f"Tool '{tool_name}' failed: {original_error}"
        )


class MaxStepsExceededError(AgentError):
    """Raised when the agent loop hits its safety iteration limit."""

    def __init__(self, max_steps):
        self.max_steps = max_steps
        super().__init__(
            f"Agent stopped after reaching the {max_steps}-step safety limit"
        )


# ===========================================================================
# 3. A TINY "AGENT" THAT USES THESE EXCEPTIONS
# ===========================================================================
class MiniAgent:
    """A stand-in agent whose only purpose is to demonstrate custom errors."""

    def __init__(self):
        # A registry mapping tool name -> the function implementing it.
        self.tools = {
            "double": lambda x: int(x) * 2,
            "shout": lambda x: str(x).upper() + "!",
        }

    def use_tool(self, name, argument):
        """Run a named tool, raising clear custom exceptions on failure."""
        # Problem 1: the tool does not exist.
        if name not in self.tools:
            raise ToolNotFoundError(
                f"No tool named '{name}'. Available: {list(self.tools)}"
            )

        # Problem 2: the tool exists but blows up while running.
        try:
            return self.tools[name](argument)
        except Exception as original:
            # `raise NEW from original` is EXCEPTION CHAINING: it keeps the
            # original error attached so the full story is visible in the
            # traceback ("ToolExecutionError ... caused by ValueError ...").
            raise ToolExecutionError(name, original) from original


def main() -> None:
    agent = MiniAgent()

    # =======================================================================
    section("A successful tool call")
    print("  use_tool('double', 21) ->", agent.use_tool("double", 21))
    print("  use_tool('shout', 'hi') ->", agent.use_tool("shout", "hi"))

    # =======================================================================
    section("Catching one SPECIFIC custom exception")
    try:
        agent.use_tool("teleport", "somewhere")
    except ToolNotFoundError as error:
        print("  caught ToolNotFoundError:")
        print("   ", error)

    # =======================================================================
    section("An exception that carries extra data")
    try:
        # "double" expects a number; passing text makes int() fail inside it.
        agent.use_tool("double", "not-a-number")
    except ToolExecutionError as error:
        print("  caught ToolExecutionError:")
        print("    message       :", error)
        print("    .tool_name    :", error.tool_name)
        print("    .original_error:", repr(error.original_error))

    # =======================================================================
    section("Catching the BASE class catches the whole family")
    # Because every specific error inherits from AgentError, one `except`
    # handles them all — handy for a top-level safety net.
    for name, arg in [("teleport", "x"), ("double", "bad")]:
        try:
            agent.use_tool(name, arg)
        except AgentError as error:
            print(f"  [{type(error).__name__}] {error}")

    # =======================================================================
    section("Raising a custom exception from a loop guard")
    def run_with_limit(max_steps):
        for step in range(1, 100):
            if step > max_steps:
                raise MaxStepsExceededError(max_steps)
            # (a real agent would do work here)
        return "finished"

    try:
        run_with_limit(max_steps=5)
    except MaxStepsExceededError as error:
        print("  caught MaxStepsExceededError:")
        print("    message    :", error)
        print("    .max_steps :", error.max_steps)

    # =======================================================================
    section("Why bother with custom exceptions?")
    print("""
    * Specific name      -> ToolNotFoundError says EXACTLY what went wrong.
    * Extra data         -> attach tool_name, status codes, retry counts.
    * Hierarchy          -> callers choose: catch one error or the whole family.
    * Chaining (raise from) -> keeps the root cause visible for debugging.
    The book's agent code defines its own exceptions for precisely these reasons.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # class InsufficientFundsError(Exception):
    #     pass
    #
    # def withdraw(balance, amount):
    #     if amount > balance:
    #         raise InsufficientFundsError(f"cannot withdraw {amount} from {balance}")
    #     return balance - amount
    #
    # try:
    #     withdraw(100, 250)
    # except InsufficientFundsError as error:
    #     print("Declined:", error)


if __name__ == "__main__":
    main()
    your_turn()
