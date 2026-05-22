# 01 — Python Basics

> **Book prerequisite:** *"Basic data structures such as variables, data types,
> lists, and dictionaries."*

This is the foundation. Every line of agent code you will ever write is built out
of the values and containers taught here.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_variables_and_types.py` | Variables, the core data types, `type()`, conversion |
| 2 | `02_numbers_and_math.py` | Integers, floats, arithmetic operators, rounding |
| 3 | `03_strings.py` | Creating, slicing, formatting, and methods of text |
| 4 | `04_lists.py` | Ordered, mutable collections — the workhorse container |
| 5 | `05_dictionaries.py` | Key→value mappings — the backbone of JSON & API data |
| 6 | `06_tuples_and_sets.py` | Immutable sequences and unique-item collections |

## How to run

From the repository root (`ai-agent-prerequisites/`):

```bash
python3 01_python_basics/01_variables_and_types.py
python3 01_python_basics/02_numbers_and_math.py
python3 01_python_basics/03_strings.py
python3 01_python_basics/04_lists.py
python3 01_python_basics/05_dictionaries.py
python3 01_python_basics/06_tuples_and_sets.py
```

Each script prints a guided walkthrough. Read the output next to the source code.

## Why this matters for AI agents

- An LLM's reply arrives as a **string** — you slice and parse it constantly.
- API requests and responses are **dictionaries** (JSON objects).
- A conversation history is a **list of dictionaries**.
- A set of "tools the agent already used" is naturally a **set**.

Master these and the rest of the book reads easily.

## Exercises

Each file ends with a `# YOUR TURN` block. Uncomment it, edit it, re-run the file,
and confirm you predicted the output correctly.
