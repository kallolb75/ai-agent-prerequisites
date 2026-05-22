"""
02_openai_example.py — Calling the OpenAI API (the LLM the book uses).

RUN IT:
    python3 08_environment_and_api_keys/02_openai_example.py

WHAT YOU WILL LEARN
-------------------
* The structure of a chat-completion call with the official `openai` SDK.
* The 'messages' format: a list of {"role", "content"} dicts.
* Reading the model's reply and the token usage out of the response.
* Tips for keeping costs tiny.

SAFE BY DEFAULT
---------------
This script checks whether the `openai` package is installed AND whether your
OPENAI_API_KEY is set:
  * Both present -> it makes ONE real, tiny, cheap API call (a fraction of a cent).
  * Otherwise    -> it runs in DEMO MODE: it explains and prints the code that
                    WOULD run, and makes no network call. It never crashes.
"""

import os
from pathlib import Path


def section(title: str) -> None:
    print(f"\n{'=' * 68}\n{title}\n{'=' * 68}")


def load_environment() -> None:
    """Load the repo-root .env file if python-dotenv is available."""
    try:
        from dotenv import load_dotenv
        env_path = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(env_path)
    except ImportError:
        # No python-dotenv — that is fine; os.getenv still reads real env vars.
        pass


def show_canonical_code() -> None:
    """Print the standard OpenAI SDK code so you learn the shape regardless."""
    print('''
    The canonical OpenAI call with the official SDK looks like this:

        from openai import OpenAI

        # OpenAI() automatically reads the OPENAI_API_KEY environment variable.
        client = OpenAI()

        response = client.chat.completions.create(
            model="gpt-4o-mini",                       # a cheap, capable model
            messages=[
                {"role": "system", "content": "You are concise."},
                {"role": "user",   "content": "Say hello in 5 words."},
            ],
            max_tokens=20,        # cap the reply length -> caps the cost
            temperature=0.7,      # 0 = focused, higher = more random
        )

        # The reply text:
        answer = response.choices[0].message.content

        # The token usage (what you are billed on):
        used = response.usage.total_tokens

    Notice the `messages` list — that exact [{"role", "content"}] shape is what
    you practised in section 01 (dictionaries) and section 07 (JSON).
    ''')


def run_demo_mode(reason: str) -> None:
    """Explain what would happen, without making a network call."""
    section("RUNNING IN DEMO MODE")
    print(f"  Reason: {reason}\n")
    show_canonical_code()
    print("  To run this for REAL:")
    print("    1. pip install -r requirements.txt")
    print("    2. cp .env.example .env   (then paste your real OPENAI_API_KEY)")
    print("    3. re-run this script")
    print("\n  A simulated response (what the real call would return):")
    print("    answer -> 'Hello there, nice to meet!'")
    print("    usage  -> ~15 total tokens  (well under one cent)")


def run_real_call() -> None:
    """Make ONE small, real OpenAI API call."""
    section("MAKING A REAL OPENAI API CALL")
    from openai import OpenAI

    # OpenAI() reads OPENAI_API_KEY from the environment automatically.
    client = OpenAI()

    # The model: prefer the OPENAI_MODEL from .env, else a cheap default.
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    print(f"  model: {model}")
    print("  sending a tiny prompt (max_tokens=20 to keep it cheap)...")

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are extremely concise."},
                {"role": "user", "content": "Say hello to a new Python learner."},
            ],
            max_tokens=20,
            temperature=0.7,
        )
    except Exception as error:
        # Common causes: invalid key (401), no billing, rate limit, offline.
        print(f"\n  The API call failed: {type(error).__name__}")
        print(f"  {error}")
        print("\n  Check: is your key valid? is billing set up? are you online?")
        return

    # --- Read the response (see section 07 file 03 for this navigation) ----
    answer = response.choices[0].message.content
    usage = response.usage

    print("\n  SUCCESS. The model replied:")
    print(f"    {answer!r}")
    print("\n  Token usage (this is what you are billed on):")
    print(f"    prompt_tokens     = {usage.prompt_tokens}")
    print(f"    completion_tokens = {usage.completion_tokens}")
    print(f"    total_tokens      = {usage.total_tokens}")

    # A rough cost estimate. Real prices change — check OpenAI's pricing page.
    approx_cost = (usage.total_tokens / 1000) * 0.0002
    print(f"  Approx cost of THIS call: about ${approx_cost:.6f} (a tiny fraction of a cent)")


def main() -> None:
    section("OpenAI API — the LLM behind your agent")
    load_environment()

    # --- Decide: real call or demo mode? ----------------------------------
    # Condition 1: is the `openai` package installed?
    try:
        import openai  # noqa: F401
        have_package = True
    except ImportError:
        have_package = False

    # Condition 2: is an API key configured (and not the placeholder)?
    api_key = os.getenv("OPENAI_API_KEY", "")
    have_key = bool(api_key) and "replace-with-your-real" not in api_key

    print(f"  openai package installed : {have_package}")
    print(f"  OPENAI_API_KEY configured: {have_key}")

    if have_package and have_key:
        run_real_call()
    elif not have_package:
        run_demo_mode("the `openai` package is not installed")
    else:
        run_demo_mode("no real OPENAI_API_KEY found in your environment / .env")

    # =======================================================================
    section("COST-SAVING TIPS (from the book's spirit)")
    # =======================================================================
    print("""
    * Use a small model (gpt-4o-mini) for learning and testing.
    * Always set max_tokens — it caps the most expensive part (the reply).
    * Keep prompts short; long conversation histories add up.
    * Set a HARD spending limit in the OpenAI dashboard (Settings -> Limits).
    * Print response.usage during development so cost is always visible.
    The book estimates under $10 for ALL its exercises — this repo, far less.
    """)


if __name__ == "__main__":
    main()
