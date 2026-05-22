"""
02_standard_library.py — A tour of the most useful built-in modules.

RUN IT:
    python3 06_modules_and_async/02_standard_library.py

WHAT YOU WILL LEARN
-------------------
Python ships with a huge "standard library" — modules you can import without
installing anything. This file tours the ones you will use building agents:

    json        convert between Python objects and JSON text
    datetime    work with dates and times
    random      randomness (and how to make it reproducible)
    os          environment variables and the operating system
    pathlib     filesystem paths, the modern way
    time        measuring durations and pausing
    collections handy specialised containers

"Batteries included" is the Python motto — reach for the stdlib first.
"""

# All of these come WITH Python. No `pip install` needed.
import json
import datetime
import random
import os
import time
from pathlib import Path
from collections import Counter, defaultdict


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # json — THE MOST IMPORTANT MODULE FOR AGENTS
    # =======================================================================
    # Every web API speaks JSON (text). `json` converts between JSON text and
    # Python dicts/lists. This is how you read API responses and send requests.
    section("json — convert between Python objects and JSON text")

    # A Python dictionary, like an API request body.
    request = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hi"}],
        "temperature": 0.7,
    }

    # dumps = "dump string": Python object -> JSON text.
    json_text = json.dumps(request, indent=2)
    print("  json.dumps() — Python dict turned into JSON text:")
    print("   ", json_text.replace("\n", "\n    "))

    # loads = "load string": JSON text -> Python object.
    incoming = '{"role": "assistant", "content": "Hello!", "tokens": 5}'
    parsed = json.loads(incoming)
    print("  json.loads() — JSON text turned back into a dict:")
    print("    parsed       =", parsed)
    print("    parsed type  =", type(parsed).__name__)
    print("    parsed['content'] =", parsed["content"])

    # =======================================================================
    # datetime — DATES AND TIMES
    # =======================================================================
    section("datetime — working with dates and times")

    now = datetime.datetime.now()
    print("  now                 =", now)
    print("  formatted (strftime)=", now.strftime("%Y-%m-%d %H:%M:%S"))
    print("  just the date       =", datetime.date.today())

    # Arithmetic with timedelta — e.g. "when does this cache entry expire?"
    in_one_hour = now + datetime.timedelta(hours=1)
    print("  one hour from now   =", in_one_hour.strftime("%H:%M:%S"))

    # =======================================================================
    # random — RANDOMNESS
    # =======================================================================
    section("random — randomness")

    print("  random.random()        =", round(random.random(), 4), "(0.0-1.0)")
    print("  random.randint(1, 100) =", random.randint(1, 100))
    print("  random.choice([...])   =",
          random.choice(["search", "calculate", "summarise"]))

    deck = [1, 2, 3, 4, 5]
    random.shuffle(deck)               # shuffles the list IN PLACE
    print("  random.shuffle(deck)   =", deck)

    # Seeding makes randomness REPRODUCIBLE — vital for testing agents.
    random.seed(42)
    first = [random.randint(1, 9) for _ in range(5)]
    random.seed(42)                    # same seed...
    second = [random.randint(1, 9) for _ in range(5)]
    print(f"  same seed -> same sequence: {first} == {second} ? {first == second}")

    # =======================================================================
    # os — THE OPERATING SYSTEM & ENVIRONMENT VARIABLES
    # =======================================================================
    # `os.environ` reads environment variables — this is how agents read API
    # keys. Section 08 covers this in depth.
    section("os — environment variables")

    print("  os.getcwd()             =", os.getcwd())
    # os.environ.get() returns None (or a default) if the variable is unset —
    # safer than os.environ['X'], which crashes when the key is missing.
    print("  os.environ.get('HOME')  =", os.environ.get("HOME"))
    print("  os.environ.get('OPENAI_API_KEY', 'not set') =",
          os.environ.get("OPENAI_API_KEY", "not set"))

    # =======================================================================
    # pathlib — FILESYSTEM PATHS
    # =======================================================================
    section("pathlib — modern filesystem paths")

    here = Path(__file__)              # the path to THIS script
    print("  this file           =", here.name)
    print("  its folder          =", here.parent.name)
    print("  its suffix          =", here.suffix)
    # Build a path by joining with the / operator (works on every OS).
    data_path = here.parent / "data" / "results.json"
    print("  built a path        =", data_path)
    print("  does it exist?      =", data_path.exists())

    # =======================================================================
    # time — DURATIONS AND PAUSES
    # =======================================================================
    section("time — measuring durations")

    start = time.perf_counter()       # best clock for measuring elapsed time
    total = sum(range(500_000))       # do a little work
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"  summing 500k numbers took {elapsed_ms:.2f} ms")
    # time.sleep(seconds) pauses execution — used for retry back-off.
    print("  (time.sleep(0.05) — pausing briefly...)")
    time.sleep(0.05)
    print("  ...done")

    # =======================================================================
    # collections — SPECIALISED CONTAINERS
    # =======================================================================
    section("collections — Counter and defaultdict")

    # Counter: counts how often each item appears — great for tallying tool use.
    tool_log = ["search", "search", "calc", "search", "summarise", "calc"]
    counts = Counter(tool_log)
    print("  Counter(tool_log)     =", counts)
    print("  most common tool      =", counts.most_common(1))

    # defaultdict: a dict that auto-creates a default value for missing keys.
    groups = defaultdict(list)        # missing keys default to an empty list
    for word in ["ant", "bee", "ape", "bat", "cat"]:
        groups[word[0]].append(word)  # no need to check "if key in dict" first
    print("  defaultdict grouping  =", dict(groups))

    # =======================================================================
    section("Where to learn more")
    print("""
    The full standard library reference: https://docs.python.org/3/library/
    For agents you will also meet: `logging`, `re` (regex), `dataclasses`,
    `typing`, `asyncio` (next file), and `urllib`.
    """)


if __name__ == "__main__":
    main()
