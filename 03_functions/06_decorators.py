"""
06_decorators.py — Decorators: wrapping a function to add behaviour.

RUN IT:
    python3 03_functions/06_decorators.py

WHAT YOU WILL LEARN
-------------------
* What the @decorator syntax actually does.
* Writing your own decorator from scratch.
* Using functools.wraps to keep the original function's identity.
* A decorator that accepts arguments.
* Two decorators you will REALLY use with agents: timing and retry.

WHY THIS MATTERS FOR AGENTS
---------------------------
LLM and web-search API calls are slow and sometimes fail. A `@retry` decorator
lets you add automatic retry behaviour to ANY function without cluttering its
body. A `@timed` decorator helps you find slow steps. This builds directly on
closures (file 04) and higher-order functions (file 03).
"""

import time
import functools


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. WHAT IS A DECORATOR?
# ===========================================================================
# A decorator is just a function that TAKES a function and RETURNS a (usually
# enhanced) function. The `@name` syntax is shorthand for reassigning the name.
#
#     @my_decorator              is exactly the same as writing
#     def foo(): ...                 def foo(): ...
#                                    foo = my_decorator(foo)
# ===========================================================================

def announce(func):
    """A minimal decorator: print a line before and after the wrapped call."""
    # `wrapper` replaces the original function. *args/**kwargs let it accept
    # whatever arguments the original function accepts.
    @functools.wraps(func)        # copies func's name/docstring onto wrapper
    def wrapper(*args, **kwargs):
        print(f"  >> calling {func.__name__}")
        result = func(*args, **kwargs)     # call the REAL function
        print(f"  << finished {func.__name__}")
        return result
    return wrapper


@announce
def say_hi(name):
    """Say hi to someone."""
    print(f"     Hi, {name}!")
    return f"greeted {name}"


# ===========================================================================
# 2. A TIMING DECORATOR
# ===========================================================================
# Measures how long the wrapped function takes. Useful for spotting slow steps
# in an agent loop.
def timed(func):
    """Print how many milliseconds `func` took to run."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  [timed] {func.__name__} took {elapsed_ms:.1f} ms")
        return result
    return wrapper


@timed
def slow_task():
    """Pretend to do slow work (e.g. an API call)."""
    time.sleep(0.15)
    return "done"


# ===========================================================================
# 3. A DECORATOR THAT TAKES ARGUMENTS
# ===========================================================================
# To pass arguments to a decorator you need ONE more layer of nesting:
#   retry(times=3)  ->  returns a decorator  ->  returns the wrapper.
def retry(times=3, delay=0.1):
    """
    Build a decorator that re-runs a function if it raises an exception.

    `times` = how many total attempts; `delay` = seconds to wait between tries.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)     # success -> return result
                except Exception as error:           # see section 05 for try/except
                    last_error = error
                    print(f"  [retry] attempt {attempt}/{times} failed: {error}")
                    if attempt < times:
                        time.sleep(delay)
            # All attempts failed — re-raise the last error so the caller knows.
            raise last_error
        return wrapper
    return decorator


# A function that fails the first two times, then succeeds. We use a closure-
# style counter via a mutable list to track the attempt number.
_call_log = {"attempts": 0}


@retry(times=4, delay=0.05)
def flaky_api_call():
    """Simulate an unreliable API that succeeds on the 3rd attempt."""
    _call_log["attempts"] += 1
    if _call_log["attempts"] < 3:
        raise ConnectionError("temporary network glitch")
    return "API responded successfully"


def main() -> None:
    # =======================================================================
    section("A basic decorator (@announce)")
    returned = say_hi("Ada")
    print("  say_hi returned:", returned)
    # functools.wraps kept the original identity intact:
    print("  say_hi.__name__ is still:", say_hi.__name__)
    print("  say_hi.__doc__  is still:", say_hi.__doc__)

    # =======================================================================
    section("A timing decorator (@timed)")
    result = slow_task()
    print("  slow_task returned:", result)

    # =======================================================================
    section("A retry decorator (@retry) — the agent's best friend")
    print("  calling a flaky API that fails twice, then succeeds:")
    answer = flaky_api_call()
    print("  final result:", answer)

    # =======================================================================
    section("Why decorators matter for agents")
    print("""
    Real agent code wraps LLM and search calls like this:

        @retry(times=3)
        @timed
        def call_llm(messages): ...

    The function body stays focused on its ONE job (calling the LLM), while
    cross-cutting concerns — retrying, timing, logging — live in reusable
    decorators. That separation keeps agent code clean as it grows.
    """)


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # def shout(func):
    #     @functools.wraps(func)
    #     def wrapper(*args, **kwargs):
    #         return func(*args, **kwargs).upper()
    #     return wrapper
    #
    # @shout
    # def message():
    #     return "hello there"
    #
    # print(message())


if __name__ == "__main__":
    main()
    your_turn()
