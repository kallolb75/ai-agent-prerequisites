"""
01_modules_and_imports.py — Importing code from other files.

RUN IT:
    python3 06_modules_and_async/01_modules_and_imports.py

WHAT YOU WILL LEARN
-------------------
* The different forms of `import`.
* Importing from the standard library vs from a local module.
* `import as` aliases.
* What `__name__` is and why `if __name__ == "__main__"` matters.
* How Python finds modules (the import path).
"""

# ===========================================================================
# IMPORTS ALWAYS GO AT THE TOP OF THE FILE (this is the standard convention).
# ===========================================================================

# --- Form 1: import the whole module -------------------------------------
# You then use its contents with a dot:  math.sqrt, math.pi
import math

# --- Form 2: import with an ALIAS ----------------------------------------
# `as` gives the module a shorter local name. (`import numpy as np` is the
# famous example.) Here we alias the standard `statistics` module.
import statistics as stats

# --- Form 3: import SPECIFIC NAMES from a module -------------------------
# You then use those names directly, with no module prefix.
from random import randint, choice

# --- Form 4: import from a LOCAL module (our own agent_helpers.py) -------
# Because agent_helpers.py sits in the SAME folder as this script, Python can
# import it directly. We pull in a few names and also the whole module.
from agent_helpers import greet, estimate_cost, DEFAULT_MODEL
import agent_helpers


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    section("Form 1: import the whole module (use module.name)")
    print("  math.pi        =", math.pi)
    print("  math.sqrt(144) =", math.sqrt(144))
    print("  math.floor(3.7)=", math.floor(3.7))

    # =======================================================================
    section("Form 2: import with an alias")
    sample = [10, 20, 20, 30, 40]
    print("  data            =", sample)
    print("  stats.mean(data)=", stats.mean(sample))
    print("  stats.median(.) =", stats.median(sample))

    # =======================================================================
    section("Form 3: import specific names (use them directly)")
    print("  randint(1, 6)   =", randint(1, 6), "(a dice roll)")
    print("  choice([...])   =", choice(["search", "calc", "summarise"]))

    # =======================================================================
    section("Form 4: importing our OWN local module")
    # Names imported individually — used with no prefix.
    print(" ", greet("Kallol"))
    print("  estimate_cost(2000) = $", estimate_cost(2000), sep="")
    print("  DEFAULT_MODEL =", DEFAULT_MODEL)

    # The whole module imported — used WITH the module prefix.
    print("  agent_helpers.VERSION      =", agent_helpers.VERSION)
    print("  agent_helpers.word_count() =",
          agent_helpers.word_count("build an ai agent from scratch"))

    # A class imported via the module object:
    watch = agent_helpers.Stopwatch()
    watch.lap("think")
    watch.lap("act")
    watch.lap("observe")
    print("  Stopwatch report:", watch.report())

    # =======================================================================
    section("What is __name__?")
    # Every module has a __name__ variable.
    #   * Run a file directly      -> its __name__ is "__main__"
    #   * Import a file            -> its __name__ is the module name
    print("  __name__ of THIS running file :", __name__)
    print("  agent_helpers.__name__        :", agent_helpers.__name__)
    print("""
    That difference is why every runnable script ends with:

        if __name__ == "__main__":
            main()

    Run the file   -> __name__ == "__main__" -> main() runs.
    Import the file -> __name__ == "the_module_name" -> main() does NOT run.
    So one file can be both a runnable program AND an importable library.
    """)

    # =======================================================================
    section("How Python finds modules (the import path)")
    import sys
    print("  Python searches these locations, in order, for an import:")
    for i, path in enumerate(sys.path[:5]):
        shown = path if path else "(current directory)"
        print(f"    {i}. {shown}")
    if len(sys.path) > 5:
        print(f"    ... and {len(sys.path) - 5} more")
    print("\n  The first entry is the script's own folder — that is why")
    print("  `from agent_helpers import greet` worked above.")


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()
