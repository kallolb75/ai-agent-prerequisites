# 05 — Error Handling

> **Beyond the book's literal list — but essential.** The book's prerequisites
> focus on basic syntax, but *every* agent you build will call an LLM or a search
> API, and those calls **fail**: network drops, rate limits, bad keys, malformed
> responses. Handling errors gracefully is not optional for agent code.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_exceptions.py` | What exceptions are, `try`/`except`/`else`/`finally`, common error types |
| 2 | `02_custom_exceptions.py` | Defining your own exception classes for clear, specific failures |

## How to run

```bash
python3 05_error_handling/01_exceptions.py
python3 05_error_handling/02_custom_exceptions.py
```

## The core idea

When something goes wrong, Python *raises* an **exception**. If nothing
*catches* it, the program crashes and prints a **traceback**. `try`/`except`
lets you catch the exception and decide what to do instead of crashing.

```python
try:
    risky_operation()           # code that might fail
except ValueError as error:     # catch one specific kind of failure
    print(f"Handled it: {error}")
```

## Why this matters for AI agents

A robust agent must survive a flaky API call:

```python
try:
    response = call_llm(messages)
except RateLimitError:
    wait_and_retry()            # back off, try again
except APIConnectionError:
    use_cached_fallback()       # degrade gracefully
```

Combine this with the `@retry` decorator from section 03 and your agent keeps
running even when the network does not.

## Golden rules

1. **Catch specific exceptions**, not bare `except:` — you want to handle the
   errors you expect, not silently swallow bugs.
2. **Never leave an `except` block empty.** At minimum, log the error.
3. Use `finally` for cleanup that must happen no matter what.
4. Raise a **custom exception** when no built-in type describes the problem well.
