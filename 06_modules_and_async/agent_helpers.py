"""
agent_helpers.py — a tiny example MODULE.

This file is a LIBRARY: it is meant to be IMPORTED by other files (see
01_modules_and_imports.py), not run on its own.

A module is just a .py file. Everything defined at the top level here —
constants, functions, classes — becomes importable by name:

    from agent_helpers import greet, DEFAULT_MODEL
    import agent_helpers
"""

# ---------------------------------------------------------------------------
# A module-level CONSTANT. Uppercase names signal "this is a constant".
# ---------------------------------------------------------------------------
DEFAULT_MODEL = "gpt-4o-mini"
VERSION = "1.0"


# ---------------------------------------------------------------------------
# Module-level FUNCTIONS — the main thing other files will import.
# ---------------------------------------------------------------------------
def greet(name: str) -> str:
    """Return a friendly greeting for `name`."""
    return f"Hello, {name}! (greeting from the agent_helpers module)"


def estimate_cost(tokens: int, price_per_1k: float = 0.00015) -> float:
    """Estimate the dollar cost of an LLM call given a token count."""
    return round((tokens / 1000) * price_per_1k, 6)


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in `text`."""
    return len(text.split())


# ---------------------------------------------------------------------------
# A module-level CLASS — also importable.
# ---------------------------------------------------------------------------
class Stopwatch:
    """A trivial helper class to show that classes are importable too."""

    def __init__(self) -> None:
        self.laps: list[str] = []

    def lap(self, label: str) -> None:
        self.laps.append(label)

    def report(self) -> str:
        return " -> ".join(self.laps) if self.laps else "(no laps)"


# ---------------------------------------------------------------------------
# This block runs ONLY if someone executes this file directly
# (`python3 agent_helpers.py`). It does NOT run on `import agent_helpers`.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("agent_helpers.py is a module meant to be IMPORTED, not run directly.")
    print("Try instead:  python3 06_modules_and_async/01_modules_and_imports.py")
    print(f"(But since you ran it: greet('there') -> {greet('there')})")
