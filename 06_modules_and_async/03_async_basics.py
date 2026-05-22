"""
03_async_basics.py — async / await: doing slow work concurrently.

RUN IT:
    python3 06_modules_and_async/03_async_basics.py

WHAT YOU WILL LEARN
-------------------
* What `async def` and `await` mean.
* Running an async program with asyncio.run().
* Why async helps with slow NETWORK calls (like LLM APIs).
* Running several async calls CONCURRENTLY with asyncio.gather().
* asyncio.wait_for() for timeouts.

THE KEY IDEA
------------
An LLM API call spends ~99% of its time WAITING for the network. `async` lets
your program start several waits at once, so total time ~= the SLOWEST call
instead of the SUM of all calls. This is why the OpenAI SDK offers an async
client. You do not need to master async to read the book — but you will see it,
so understand the shape.
"""

import asyncio
import time


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. A REGULAR (SYNCHRONOUS) FUNCTION
# ===========================================================================
# This BLOCKS: while it sleeps, nothing else can run.
def fetch_sync(name: str, seconds: float) -> str:
    """Pretend to call a slow API synchronously."""
    time.sleep(seconds)                       # blocks the whole program
    return f"{name} (took {seconds}s)"


# ===========================================================================
# 2. AN ASYNC FUNCTION (A "COROUTINE")
# ===========================================================================
# `async def` defines a coroutine. Inside it, `await` means "this will take a
# while — pause me and let other coroutines run until the result is ready."
async def fetch_async(name: str, seconds: float) -> str:
    """Pretend to call a slow API asynchronously."""
    print(f"    -> {name}: starting (will take {seconds}s)")
    # asyncio.sleep is the async version of time.sleep. Crucially, while one
    # coroutine awaits here, OTHER coroutines are free to run.
    await asyncio.sleep(seconds)
    print(f"    <- {name}: done")
    return f"{name} (took {seconds}s)"


# ===========================================================================
# 3. RUN ASYNC CALLS ONE AFTER ANOTHER (no speed-up)
# ===========================================================================
async def run_sequentially() -> None:
    """await each call before starting the next -> times ADD UP."""
    start = time.perf_counter()
    r1 = await fetch_async("call-1", 0.5)
    r2 = await fetch_async("call-2", 0.5)
    r3 = await fetch_async("call-3", 0.5)
    elapsed = time.perf_counter() - start
    print(f"  results: {[r1, r2, r3]}")
    print(f"  sequential total: {elapsed:.2f}s  (~0.5 + 0.5 + 0.5)")


# ===========================================================================
# 4. RUN ASYNC CALLS CONCURRENTLY (the big win)
# ===========================================================================
async def run_concurrently() -> None:
    """
    asyncio.gather() starts ALL coroutines at once and waits for them all.
    Total time ~= the SLOWEST call, not the sum.
    """
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_async("call-A", 0.5),
        fetch_async("call-B", 0.5),
        fetch_async("call-C", 0.5),
    )
    elapsed = time.perf_counter() - start
    print(f"  results: {results}")
    print(f"  concurrent total: {elapsed:.2f}s  (~max(0.5, 0.5, 0.5))")


# ===========================================================================
# 5. TIMEOUTS
# ===========================================================================
async def run_with_timeout() -> None:
    """asyncio.wait_for() cancels a call that takes too long."""
    try:
        # Allow only 0.3s, but the call needs 1.0s -> it will time out.
        result = await asyncio.wait_for(fetch_async("slow-call", 1.0), timeout=0.3)
        print("  got:", result)
    except asyncio.TimeoutError:
        print("  the call exceeded the 0.3s timeout and was cancelled")


# ===========================================================================
# 6. THE TOP-LEVEL ASYNC ENTRY POINT
# ===========================================================================
# `async def` functions cannot be called like normal functions — calling one
# just creates a coroutine object. asyncio.run() actually EXECUTES it, starting
# the "event loop" that schedules all the coroutines.
async def main() -> None:
    section("Synchronous baseline (for comparison)")
    start = time.perf_counter()
    for name in ["s1", "s2", "s3"]:
        fetch_sync(name, 0.3)
    print(f"  3 blocking calls of 0.3s each took {time.perf_counter() - start:.2f}s")

    section("Async, but awaited one-by-one (no concurrency)")
    await run_sequentially()

    section("Async with asyncio.gather (CONCURRENT — the point of async)")
    await run_concurrently()

    section("Async with a timeout")
    await run_with_timeout()

    section("Summary")
    print("""
    * `async def`        defines a coroutine.
    * `await x`          pauses here until x is ready, freeing the loop to
                         run other coroutines meanwhile.
    * asyncio.run(main()) starts everything from normal (sync) code.
    * asyncio.gather(...) runs many coroutines CONCURRENTLY — the real win
                          for slow network/LLM calls.
    The OpenAI SDK's AsyncOpenAI client exists so you can do exactly this.
    """)


if __name__ == "__main__":
    # asyncio.run() is the bridge from ordinary code into the async world.
    asyncio.run(main())
