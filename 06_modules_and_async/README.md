# 06 — Modules and Async

> **Beyond the book's literal list — but you will need both.** Agent code is
> split across multiple files (**modules**), and modern LLM SDKs are **async** so
> they can wait on slow network calls efficiently. This short section gets you
> comfortable with both.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| — | `agent_helpers.py` | A tiny *module* — imported by file 01, not run directly |
| 1 | `01_modules_and_imports.py` | `import`, the import path, `if __name__ == "__main__"` |
| 2 | `02_standard_library.py` | The most useful built-in modules (`json`, `datetime`, `random`, ...) |
| 3 | `03_async_basics.py` | `async`/`await`, `asyncio.run`, running calls concurrently |

## How to run

```bash
python3 06_modules_and_async/01_modules_and_imports.py
python3 06_modules_and_async/02_standard_library.py
python3 06_modules_and_async/03_async_basics.py
```

`agent_helpers.py` is **not** meant to be run on its own — it is a library that
file 01 imports. Running it directly just prints a short note.

## What is a module?

A **module** is simply a `.py` file. Any file's functions, classes, and variables
can be reused in another file with `import`:

```python
import json                       # a standard-library module
from agent_helpers import greet    # one name from a local module
```

## `if __name__ == "__main__"` — the most important line you keep seeing

Every runnable file in this repo ends with:

```python
if __name__ == "__main__":
    main()
```

When you **run** a file, Python sets its `__name__` to `"__main__"`, so `main()`
runs. When you **import** that file, `__name__` is the module's name instead, so
`main()` does **not** run. This lets a file be both a runnable program *and* an
importable library. File 01 demonstrates this directly.

## Why async matters for AI agents

An LLM call takes 1–10 seconds, almost all of it spent *waiting* on the network.
With `async`, your program can fire off several calls and let them wait
*together* instead of one after another:

- **Sync:** 3 calls × 2s each = **6 seconds**
- **Async (concurrent):** 3 calls at once ≈ **2 seconds**

The OpenAI SDK ships an async client (`AsyncOpenAI`) for exactly this reason.
