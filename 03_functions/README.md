# 03 — Functions

> **Book prerequisite:** *"Defining and calling functions."*

A function is a **named, reusable block of code**. You define it once and call it
as many times as you like. Functions are how you break an agent into understandable
pieces: `call_llm()`, `run_tool()`, `parse_response()`, and so on.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_defining_functions.py` | `def`, parameters, `return`, docstrings |
| 2 | `02_arguments.py` | Positional/keyword args, defaults, `*args`, `**kwargs` |
| 3 | `03_lambdas_and_higher_order.py` | Anonymous functions, `map`/`filter`/`sorted`, functions as values |
| 4 | `04_scope_and_closures.py` | Local vs global scope, closures |
| 5 | `05_type_hints.py` | Annotating types — heavily used in modern agent code |
| 6 | `06_decorators.py` | Wrapping functions — retries, timing, logging |

## How to run

```bash
python3 03_functions/01_defining_functions.py
python3 03_functions/02_arguments.py
python3 03_functions/03_lambdas_and_higher_order.py
python3 03_functions/04_scope_and_closures.py
python3 03_functions/05_type_hints.py
python3 03_functions/06_decorators.py
```

## Anatomy of a function

```python
def greet(name: str, excited: bool = False) -> str:
    """Return a greeting for `name`."""        # <- docstring
    punctuation = "!" if excited else "."
    return f"Hello, {name}{punctuation}"        # <- return value

message = greet("Ada", excited=True)            # <- calling the function
```

- `def` starts the definition.
- `name`, `excited` are **parameters**; `excited` has a **default value**.
- `: str`, `-> str` are **type hints** (file 05).
- `return` sends a value back to the caller.

## Why this matters for AI agents

Files 05 and 06 go slightly beyond the book's literal list, but for a good reason:

- **Type hints** — every modern agent codebase (and the OpenAI SDK itself) uses
  them. They make tool definitions self-documenting.
- **Decorators** — the natural way to add *retry-on-failure* and *logging* around
  flaky LLM/API calls, which you will do constantly.
