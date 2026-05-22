"""
04_error_handling_for_apis.py — Making API calls ROBUST.

RUN IT:
    python3 07_rest_api_and_http/04_error_handling_for_apis.py

WHAT YOU WILL LEARN
-------------------
* Why network calls fail, and the categories of failure.
* Always checking the status code before trusting a response.
* Timeouts — never let a call hang forever.
* Retrying transient failures with exponential back-off.
* A reusable, robust "call an API" function.

This combines section 05 (exceptions) with section 07 (HTTP). It is the single
most practical file for keeping a real agent alive.
"""

import time
import http_helper


def section(title: str) -> None:
    print(f"\n{'=' * 68}\n{title}\n{'=' * 68}")


def main() -> None:
    # =======================================================================
    section("1. WHY API CALLS FAIL")
    # =======================================================================
    print("""
    Network calls are unreliable by nature. Plan for these failure modes:

      TRANSIENT (retry usually fixes it):
        * timeout            — server too slow / network blip
        * 429 Too Many Requests — you hit a rate limit
        * 5xx server errors  — the server had a temporary problem
        * connection dropped

      PERMANENT (retrying will NOT help — fix the cause):
        * 401 Unauthorized   — bad/missing API key
        * 400 Bad Request    — malformed request body
        * 404 Not Found      — wrong URL/endpoint

    Strategy: RETRY transient errors (with a growing delay); FAIL FAST and
    report permanent ones.
    """)

    # =======================================================================
    section("2. ALWAYS CHECK THE STATUS CODE")
    # =======================================================================
    # A response object exists even for a 404 or 500. Getting a response is
    # NOT the same as getting a USABLE result. Always inspect the code first.
    def classify_status(code: int) -> str:
        if 200 <= code < 300:
            return "OK — use the body"
        if code == 429:
            return "RATE LIMITED — wait, then retry"
        if 400 <= code < 500:
            return "CLIENT ERROR — fix the request, do not retry"
        if 500 <= code < 600:
            return "SERVER ERROR — retry after a short wait"
        return "unexpected"

    for code in [200, 400, 401, 429, 500, 503]:
        print(f"  {code} -> {classify_status(code)}")

    # =======================================================================
    section("3. TIMEOUTS — NEVER WAIT FOREVER")
    # =======================================================================
    print("""
    ALWAYS pass a timeout. Without one, a stalled server can freeze your agent
    indefinitely.

        requests.get(url, timeout=10)         # give up after 10 seconds

    When the timeout fires, `requests` raises requests.exceptions.Timeout;
    `urllib` raises a socket timeout. Either way: catch it and retry.
    """)

    # A live demo of a timeout: ask for a 1s response but allow only 0.001s.
    try:
        http_helper.http_get("https://jsonplaceholder.typicode.com/todos/1",
                             timeout=0.001)
        print("  (call unexpectedly succeeded within 1ms)")
    except Exception as error:
        print(f"  a 0.001s timeout failed as expected: {type(error).__name__}")

    # =======================================================================
    section("4. RETRY WITH EXPONENTIAL BACK-OFF")
    # =======================================================================
    # "Exponential back-off" = wait longer after each failed attempt
    # (e.g. 1s, 2s, 4s). This avoids hammering a struggling server and is the
    # standard way to handle 429 / 5xx / timeouts.

    # A fake API that fails twice, then succeeds — so we can see retries work
    # without depending on a real flaky server.
    attempt_tracker = {"count": 0}

    def unreliable_api_call() -> str:
        attempt_tracker["count"] += 1
        if attempt_tracker["count"] < 3:
            raise ConnectionError("temporary network glitch")
        return "data successfully retrieved"

    def call_with_retry(func, max_attempts: int = 5, base_delay: float = 0.1):
        """Call `func`, retrying transient failures with exponential back-off."""
        for attempt in range(1, max_attempts + 1):
            try:
                return func()                       # success -> return at once
            except (ConnectionError, TimeoutError) as error:
                if attempt == max_attempts:
                    # Out of attempts — give up and re-raise.
                    print(f"  attempt {attempt}: failed, no attempts left")
                    raise
                delay = base_delay * (2 ** (attempt - 1))   # 0.1, 0.2, 0.4, ...
                print(f"  attempt {attempt}: failed ({error}); "
                      f"retrying in {delay:.1f}s")
                time.sleep(delay)

    print("  calling an API that fails twice, then succeeds:")
    outcome = call_with_retry(unreliable_api_call)
    print(f"  final result: {outcome!r}")

    # =======================================================================
    section("5. A REUSABLE ROBUST API-CALL FUNCTION")
    # =======================================================================
    # This ties everything together: status check + retry on transient codes.
    def robust_get(url: str, max_attempts: int = 3) -> dict | None:
        """
        GET a URL and return parsed JSON, or None on permanent failure.
        Retries timeouts and 429/5xx; fails fast on 4xx.
        """
        for attempt in range(1, max_attempts + 1):
            try:
                result = http_helper.http_get(url, timeout=10)
            except Exception as error:
                # A network-level failure (timeout, DNS, connection refused).
                if attempt == max_attempts:
                    print(f"  network error, giving up: {error}")
                    return None
                print(f"  network error (attempt {attempt}), retrying...")
                time.sleep(0.2 * attempt)
                continue

            # We got an HTTP response — now judge its status code.
            if result.ok:
                return result.json()
            if result.status_code == 429 or result.status_code >= 500:
                # Transient — worth another try.
                if attempt == max_attempts:
                    print(f"  status {result.status_code}, out of retries")
                    return None
                print(f"  status {result.status_code} (attempt {attempt}), retrying...")
                time.sleep(0.2 * attempt)
                continue
            # 4xx (other than 429) — permanent. Do not retry.
            print(f"  status {result.status_code}: permanent error, not retrying")
            return None
        return None

    try:
        data = robust_get("https://jsonplaceholder.typicode.com/todos/1")
        if data is not None:
            print(f"  robust_get succeeded: title = {data.get('title')!r}")
        else:
            print("  robust_get returned None")
    except Exception as error:
        print(f"  (network unavailable — skipping live robust_get: {error})")

    # =======================================================================
    section("6. KEY TAKEAWAYS")
    # =======================================================================
    print("""
    * A response object is not a SUCCESS — always check .status_code first.
    * ALWAYS set a timeout on every network call.
    * RETRY transient failures (timeout, 429, 5xx) with exponential back-off.
    * FAIL FAST on permanent failures (400, 401, 404) — retrying wastes time.
    * The @retry decorator from section 03 packages this pattern neatly.
    * The OpenAI SDK has retries built in — but knowing this lets you tune
      and debug it.
    """)


if __name__ == "__main__":
    main()
