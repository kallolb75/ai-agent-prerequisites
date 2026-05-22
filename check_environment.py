"""
check_environment.py — verify your setup before you start.

WHAT THIS DOES
--------------
Run this FIRST. It inspects your machine and tells you, in plain language,
whether you are ready to work through this repository:

  1. Is your Python version new enough? (the book recommends 3.12+)
  2. Are you running inside a virtual environment? (recommended)
  3. Are the third-party packages installed? (needed for sections 07–09)
  4. Is your .env file present with API keys? (needed for sections 08–09)

HOW TO RUN
----------
    python3 check_environment.py

This script uses ONLY the Python standard library, so it works even before you
run `pip install -r requirements.txt`. Nothing here costs money or hits the network.
"""

# ---------------------------------------------------------------------------
# Imports — every name below ships with Python itself (the "standard library").
# ---------------------------------------------------------------------------
import sys              # information about the running Python interpreter
import os               # operating-system helpers (environment, paths)
import platform         # human-readable OS / machine details
import importlib.util   # lets us check if a package is installed WITHOUT importing it
from pathlib import Path  # modern, object-oriented filesystem paths


# A couple of tiny helpers so the output is easy to scan.
# These are plain ASCII so they render correctly in every terminal.
PASS = "[ OK ]"
WARN = "[WARN]"
FAIL = "[FAIL]"


def print_header(title: str) -> None:
    """Print a section title surrounded by a divider line."""
    line = "=" * 70
    print(f"\n{line}\n{title}\n{line}")


def check_python_version() -> bool:
    """
    Check #1: Is the Python version 3.12 or newer?

    `sys.version_info` is a tuple-like object: (major, minor, micro, ...).
    For Python 3.12.0 it is (3, 12, 0, 'final', 0).
    """
    print_header("1. Python version")

    major = sys.version_info.major
    minor = sys.version_info.minor

    # Show the full version string and where the interpreter lives on disk.
    print(f"   Detected: Python {platform.python_version()}")
    print(f"   Location: {sys.executable}")

    # The book recommends 3.12+. We treat 3.10+ as "works but upgrade soon".
    if (major, minor) >= (3, 12):
        print(f"{PASS} Python {major}.{minor} meets the recommended 3.12+.")
        return True
    elif (major, minor) >= (3, 10):
        print(f"{WARN} Python {major}.{minor} works, but the book recommends 3.12+.")
        return True
    else:
        print(f"{FAIL} Python {major}.{minor} is too old. Install Python 3.12+.")
        return False


def check_virtual_environment() -> bool:
    """
    Check #2: Are we inside a virtual environment?

    When a venv is active, `sys.prefix` (where this Python lives) differs from
    `sys.base_prefix` (where the system Python lives). If they are equal, no
    venv is active.
    """
    print_header("2. Virtual environment")

    in_venv = sys.prefix != sys.base_prefix

    if in_venv:
        print(f"{PASS} A virtual environment is active.")
        print(f"   venv path: {sys.prefix}")
        return True
    else:
        print(f"{WARN} No virtual environment detected (this is only a recommendation).")
        print("   Create and activate one with:")
        print('       python3 -m venv .venv')
        print('       source .venv/bin/activate')
        return True  # not fatal — just advice


def is_package_installed(package_name: str) -> bool:
    """
    Return True if `package_name` can be imported, without actually importing it.

    `importlib.util.find_spec` looks the package up on the import path and
    returns None if it is not installed. This is faster and safer than a
    try/except import for a simple availability check.
    """
    return importlib.util.find_spec(package_name) is not None


def check_packages() -> bool:
    """
    Check #3: Are the third-party packages from requirements.txt installed?

    Sections 01–06 need none of these. Sections 07–09 do.
    """
    print_header("3. Third-party packages (needed for sections 07-09)")

    # Map the "import name" -> "pip install name". They differ for some packages:
    # you `pip install python-dotenv` but you `import dotenv`.
    packages = {
        "requests": "requests",
        "dotenv": "python-dotenv",
        "openai": "openai",
        "tavily": "tavily-python",
    }

    all_present = True
    for import_name, pip_name in packages.items():
        if is_package_installed(import_name):
            print(f"{PASS} {pip_name:<16} (import '{import_name}')")
        else:
            all_present = False
            print(f"{WARN} {pip_name:<16} not installed (import '{import_name}')")

    if not all_present:
        print("\n   Install the missing packages with:")
        print("       pip install -r requirements.txt")
        print("   (You can still do sections 01-06 without them.)")

    return all_present


def check_env_file() -> bool:
    """
    Check #4: Does a .env file exist, and does it hold real-looking API keys?

    We do NOT print the key values — that would leak secrets into your terminal
    history. We only report whether each key is present and non-placeholder.
    """
    print_header("4. API keys (.env file, needed for sections 08-09)")

    # `Path(__file__).parent` is the folder THIS script lives in, so the check
    # works no matter what directory you run the script from.
    env_path = Path(__file__).parent / ".env"

    if not env_path.exists():
        print(f"{WARN} No .env file found at: {env_path}")
        print("   Create one (only needed for sections 08-09) with:")
        print("       cp .env.example .env")
        print("   then paste your real keys into it.")
        return False

    print(f"{PASS} Found .env file at: {env_path}")

    # Read the file line by line and pull out KEY=VALUE pairs ourselves.
    # We avoid importing python-dotenv here so this check works even if that
    # package is not installed yet.
    values: dict[str, str] = {}
    for raw_line in env_path.read_text().splitlines():
        line = raw_line.strip()
        # Skip blank lines and comments.
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip()

    # A key counts as "configured" only if it is present AND not still the
    # placeholder text shipped in .env.example.
    def looks_real(key: str, bad_substring: str) -> None:
        value = values.get(key, "")
        if not value:
            print(f"{WARN} {key} is missing from .env")
        elif bad_substring in value:
            print(f"{WARN} {key} still holds the placeholder value — paste your real key.")
        else:
            # Show only a masked preview so we never reveal the secret.
            preview = value[:6] + "..." + value[-2:] if len(value) > 10 else "set"
            print(f"{PASS} {key} is set ({preview})")

    looks_real("OPENAI_API_KEY", "replace-with-your-real")
    looks_real("TAVILY_API_KEY", "replace-with-your-real")

    return True


def main() -> None:
    """Run every check and print a final summary."""
    print("\n" + "#" * 70)
    print("#  AI Agent Prerequisites — Environment Check")
    print("#" * 70)
    print(f"Operating system: {platform.system()} {platform.release()}")

    # Run each check. Each function prints its own detailed report and returns
    # a simple True/False that we collect for the summary.
    results = {
        "Python version": check_python_version(),
        "Virtual environment": check_virtual_environment(),
        "Packages": check_packages(),
        "API keys": check_env_file(),
    }

    print_header("Summary")
    for name, ok in results.items():
        symbol = PASS if ok else WARN
        print(f"   {symbol}  {name}")

    print(
        "\nYou are ready for sections 01-07 as long as 'Python version' is OK.\n"
        "Sections 08-09 also need 'Packages' and 'API keys'.\n"
    )


# This guard means: "only run main() when this file is executed directly,
# not when it is imported by another file." You will see this pattern in
# every runnable script in this repo — section 06 explains it in depth.
if __name__ == "__main__":
    main()
