"""
01_loading_env_vars.py — Reading API keys safely from the environment.

RUN IT:
    python3 08_environment_and_api_keys/01_loading_env_vars.py

WHAT YOU WILL LEARN
-------------------
* Why you must NEVER hard-code an API key in source code.
* What environment variables are.
* Reading them with os.environ / os.getenv.
* Loading a .env file with the python-dotenv package.
* A safe pattern for fetching a required key.

This script is read-only and makes no network calls. It will not reveal your
actual key values — it only reports whether they are set.
"""

import os
from pathlib import Path


def section(title: str) -> None:
    print(f"\n{'=' * 68}\n{title}\n{'=' * 68}")


def main() -> None:
    # =======================================================================
    section("1. THE GOLDEN RULE: NEVER HARD-CODE SECRETS")
    # =======================================================================
    print("""
    NEVER write this:

        api_key = "sk-abc123realkey"          # <-- DANGEROUS

    If that line is committed to git, your key is leaked forever — even if you
    delete it later, it stays in the git history. Leaked keys get found by bots
    within minutes and can run up a real bill.

    INSTEAD: keep the key OUTSIDE your code, in an 'environment variable', and
    read it at runtime. That is what this whole file is about.
    """)

    # =======================================================================
    section("2. WHAT IS AN ENVIRONMENT VARIABLE?")
    # =======================================================================
    print("""
    An environment variable is a name=value pair that lives in your operating
    system / shell session, not in your code. Programs can read them.

    You can set one for a single command in the terminal:

        OPENAI_API_KEY=sk-xxx python3 my_script.py

    ...or export it for the whole shell session:

        export OPENAI_API_KEY=sk-xxx

    But typing keys by hand every time is tedious — hence the .env file (part 4).
    """)

    # =======================================================================
    section("3. READING ENVIRONMENT VARIABLES WITH os")
    # =======================================================================
    # os.environ behaves like a dictionary of every environment variable.
    print("  A few harmless environment variables on your system:")
    for name in ["HOME", "USER", "SHELL"]:
        print(f"    {name:<6} = {os.environ.get(name)}")

    # TWO ways to read one — note the difference when the key is MISSING:
    #   os.environ["X"]  -> raises KeyError if missing (crashes)
    #   os.getenv("X")   -> returns None (or a default) if missing (safe)
    print("\n  os.getenv('OPENAI_API_KEY')          ->",
          "set" if os.getenv("OPENAI_API_KEY") else "not set")
    print("  os.getenv('OPENAI_API_KEY', 'fallback') ->",
          "set" if os.getenv("OPENAI_API_KEY") else "fallback")
    print("  -> prefer os.getenv(): it will not crash on a missing key.")

    # =======================================================================
    section("4. LOADING A .env FILE WITH python-dotenv")
    # =======================================================================
    print("""
    A .env file is a plain text file of KEY=value lines:

        OPENAI_API_KEY=sk-your-real-key
        TAVILY_API_KEY=tvly-your-real-key

    The `python-dotenv` package reads that file and loads each pair into the
    environment, so the rest of your code can just use os.getenv(). Typical use:

        from dotenv import load_dotenv
        load_dotenv()                       # reads .env from the current dir
        key = os.getenv("OPENAI_API_KEY")
    """)

    # The repo's .env lives at the repository ROOT, which is the PARENT of this
    # file's folder. Build that path explicitly so it works from anywhere.
    repo_root = Path(__file__).resolve().parent.parent
    env_path = repo_root / ".env"
    print(f"  Looking for a .env file at: {env_path}")

    # Try to actually use python-dotenv (it ships in requirements.txt).
    try:
        from dotenv import load_dotenv
        if env_path.exists():
            load_dotenv(env_path)
            print("  python-dotenv loaded your .env file.")
        else:
            print("  No .env file yet. Create one with:  cp .env.example .env")
    except ImportError:
        print("  python-dotenv is not installed yet. Install it with:")
        print("      pip install -r requirements.txt")

    # =======================================================================
    section("5. A SAFE 'GET REQUIRED KEY' HELPER")
    # =======================================================================
    # A reusable function that fetches a key and gives a CLEAR error if it is
    # missing — far better than a confusing crash deep inside an API call.
    def get_required_env(name: str) -> str:
        """Return the value of env var `name`, or raise a clear error."""
        value = os.getenv(name)
        if not value:
            raise RuntimeError(
                f"Missing required environment variable: {name}. "
                f"Add it to your .env file (see .env.example)."
            )
        return value

    # Demonstrate it WITHOUT crashing the script.
    for key_name in ["OPENAI_API_KEY", "TAVILY_API_KEY"]:
        try:
            value = get_required_env(key_name)
            # Mask the value — NEVER print a real secret in full.
            masked = value[:6] + "..." + value[-2:] if len(value) > 10 else "set"
            print(f"  {key_name}: present ({masked})")
        except RuntimeError as error:
            print(f"  {key_name}: {error}")

    # =======================================================================
    section("6. CHECKLIST")
    # =======================================================================
    print("""
    [ ] Secrets live in .env, never in .py files.
    [ ] .env is listed in .gitignore (it is, in this repo).
    [ ] Code reads keys with os.getenv() after load_dotenv().
    [ ] A missing key produces a clear, early error message.
    Files 02 and 03 build directly on this to call real APIs.
    """)


if __name__ == "__main__":
    main()
