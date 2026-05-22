# AI Agent Prerequisites — Python From Scratch

A **comprehensive, runnable** Python study repository that covers every prerequisite
listed in Chapter 1 of *Build an AI Agent (From Scratch)*.

Every concept the book expects you to already know is taught here with **heavily
commented, self-contained example scripts** that you can run one by one. By the time
you finish this repo, you will be fully prepared to start building LLM agents.

---

## Who this is for

You are about to read a book that builds LLM agents using *plain Python* — no big
frameworks. The book assumes you already know Python fundamentals, can set up a dev
environment, can call REST APIs, and can manage API keys. This repository teaches
exactly those things, in the same order the book lists them.

---

## How this repo maps to the book's prerequisites

The book's Chapter 1 lists four required preparations. Here is where each is covered:

| Book prerequisite | Covered in |
| --- | --- |
| **1. Basic Knowledge of Python** — variables, data types, lists, dictionaries | `01_python_basics/` |
| **1. Basic Knowledge of Python** — `if`, `for`/`while` loops | `02_control_flow/` |
| **1. Basic Knowledge of Python** — defining & calling functions | `03_functions/` |
| **1. Basic Knowledge of Python** — basic OOP / classes | `04_oop/` |
| *(Agent code relies heavily on these too)* — exceptions | `05_error_handling/` |
| *(Agent code relies heavily on these too)* — modules & `async`/`await` | `06_modules_and_async/` |
| **3. External Services** — REST API & HTTP request concepts | `07_rest_api_and_http/` |
| **2. Development Environment Setup** + **3. API Keys** | `08_environment_and_api_keys/` |
| **Capstone** — a tiny agent that uses everything above | `09_mini_agent/` |

Sections 5 and 6 go slightly *beyond* the literal book list, because real agent code
is full of `try/except` blocks and `async` calls. They are short and worth your time.

---

## Repository layout

```
ai-agent-prerequisites/
├── README.md                  <- you are here (start here)
├── requirements.txt           <- third-party packages used by sections 07–09
├── .env.example               <- template for your API keys (copy to .env)
├── .gitignore                 <- keeps your real .env and venv out of git
├── check_environment.py       <- run this FIRST to verify your setup
│
├── 01_python_basics/          <- variables, types, strings, lists, dicts, sets
├── 02_control_flow/           <- if / for / while / comprehensions / match
├── 03_functions/              <- functions, args, lambdas, scope, type hints, decorators
├── 04_oop/                    <- classes, inheritance, dunder methods, dataclasses
├── 05_error_handling/         <- exceptions and custom exception classes
├── 06_modules_and_async/      <- imports, the standard library, async/await
├── 07_rest_api_and_http/      <- HTTP concepts, the `requests` library, JSON
├── 08_environment_and_api_keys/ <- venvs, pip/uv, loading API keys, OpenAI & Tavily
└── 09_mini_agent/             <- a from-scratch agent loop that ties it all together
```

Each numbered folder has its **own `README.md`** explaining the topic, the files in
order, and exercises. Files are numbered so you read them top to bottom.

---

## Quick start

### Step 0 — Open a terminal in this folder

```bash
cd "/Users/kallol/Development Projects/PythonProjects/ai-agent-prerequisites"
```

> The path contains a space, so always wrap it in quotes.

### Step 1 — Confirm Python 3.12+ is installed

```bash
python3 --version
```

You should see `Python 3.12.x` or higher. If not, see
`08_environment_and_api_keys/README.md` for installation instructions.

### Step 2 — Create and activate a virtual environment

A *virtual environment* is an isolated, per-project copy of Python and its packages.
It keeps this project's dependencies from colliding with anything else on your machine.

```bash
# Create a venv in a folder named .venv
python3 -m venv .venv

# Activate it (macOS / Linux, zsh or bash)
source .venv/bin/activate

# Your prompt now starts with (.venv) — that means it is active.
# To leave the venv later, just run:  deactivate
```

### Step 3 — Install the third-party packages

Sections 01–06 use **only the Python standard library** and need no installation.
Sections 07–09 need a few packages:

```bash
pip install -r requirements.txt
```

### Step 4 — Verify everything

```bash
python3 check_environment.py
```

This prints your Python version, whether you are inside a venv, which packages are
installed, and whether your API keys are configured. Fix anything it flags.

### Step 5 — Start learning

Open `01_python_basics/README.md` and work forward. To run any example:

```bash
python3 01_python_basics/01_variables_and_types.py
```

Every script prints output and explains itself as it runs.

---

## Setting up API keys (needed only for sections 08–09)

Sections 01–07 run **completely offline** and cost nothing. Only sections 08 and 09
talk to real services. To run those:

1. Copy the template:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` in your editor and paste in your real keys:
   - **OpenAI** — create one at <https://platform.openai.com/api-keys>
   - **Tavily** — create one at <https://app.tavily.com/>
3. **Never commit `.env`.** It is already listed in `.gitignore`.

Even without keys, the section 08–09 scripts will run in a "demo mode" that explains
what *would* happen — so you can still read and learn from them safely.

---

## Cost notes (from the book)

- **OpenAI**: pay-as-you-go. The book estimates **under $10** for all its exercises.
  This repo's examples use the cheapest models and tiny prompts — expect **a few
  cents** total. You can also set a hard spending limit in your OpenAI dashboard.
- **Tavily**: the free tier gives **1,000 searches/month**, far more than you need.

---

## Recommended order

1. `check_environment.py`
2. `01_python_basics/` → `02_control_flow/` → `03_functions/` → `04_oop/`
3. `05_error_handling/` → `06_modules_and_async/`
4. `07_rest_api_and_http/`
5. `08_environment_and_api_keys/`
6. `09_mini_agent/` — the payoff: a real (tiny) agent loop.

Take your time. Run every file. Change the code and re-run it — that is how it sticks.
