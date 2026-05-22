# 08 — Development Environment & API Keys

> **Book prerequisites 2 & 3:** *"Development Environment Setup"* and
> *"API Keys and External Services."*

This section is part **guide** (this README) and part **runnable code** (the
three `.py` files). The README is the full setup walkthrough; the scripts show
how Python actually *reads and uses* your API keys.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_loading_env_vars.py` | Reading API keys safely from environment / `.env` |
| 2 | `02_openai_example.py` | Calling the OpenAI API (real call if a key is set, else demo) |
| 3 | `03_tavily_example.py` | Calling the Tavily search API (real call if a key is set, else demo) |

```bash
python3 08_environment_and_api_keys/01_loading_env_vars.py
python3 08_environment_and_api_keys/02_openai_example.py
python3 08_environment_and_api_keys/03_tavily_example.py
```

Files 02 and 03 run in a safe **demo mode** when no key (or no SDK) is present —
they never crash and never cost money unless you have set things up.

---

# Part A — Development Environment Setup

## A.1 Install Python 3.12+

You already have **Python 3.12.0** (the book recommends 3.12+), so you can skip
this. For reference, on macOS the options are:

- **python.org installer** (what you have): download from
  <https://www.python.org/downloads/> and run the `.pkg`. It also installs a
  "Install Certificates.command" — run it once so HTTPS works.
- **Homebrew:** `brew install python@3.12`

Verify:

```bash
python3 --version        # -> Python 3.12.x
```

## A.2 Install a code editor — VS Code

Download VS Code from <https://code.visualstudio.com/>. After installing, add the
**Python extension** (by Microsoft) from the Extensions panel. It gives you
syntax highlighting, autocompletion, the ability to run a file with one click,
and inline display of type-hint errors.

Open this repo in VS Code:

```bash
code "/Users/kallol/Development Projects/PythonProjects/ai-agent-prerequisites"
```

## A.3 Virtual environments (venv)

A **virtual environment** is a private, per-project copy of Python's package set.
It stops this project's dependencies from clashing with other projects.

```bash
# from the repo root: ai-agent-prerequisites/
python3 -m venv .venv          # create it (one time)
source .venv/bin/activate      # activate it (every new terminal)
# prompt now shows (.venv)
deactivate                     # leave it when done
```

In VS Code: after creating `.venv`, open the Command Palette
(`Cmd+Shift+P`) → "Python: Select Interpreter" → pick the one inside `.venv`.

## A.4 Installing packages — `pip` and `uv`

**`pip`** is Python's built-in package installer. With your venv active:

```bash
pip install -r requirements.txt        # install everything this repo needs
pip install openai                     # install one package
pip list                               # see what is installed
pip show openai                        # details about one package
```

**`uv`** is a newer, much faster drop-in alternative (written in Rust). It is
optional but increasingly common. Install it once:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then the same operations are:

```bash
uv venv                       # create a venv (.venv)
source .venv/bin/activate
uv pip install -r requirements.txt     # install (much faster than pip)
```

Either tool is fine for this book. Use `pip` if unsure — it is already installed.

---

# Part B — API Keys and External Services

The book uses two external services. Both have free signup.

## B.1 OpenAI API key (the LLM)

1. Go to <https://platform.openai.com/> and sign up / log in.
2. Open <https://platform.openai.com/api-keys> → **"Create new secret key"**.
3. Copy the key (it starts with `sk-`). **You only see it once** — copy it now.
4. Add **billing**: OpenAI's API is pay-as-you-go and separate from ChatGPT
   Plus. Go to **Settings → Billing**, add a payment method, and add a small
   amount of credit (e.g. $5–$10).
5. **Set a usage limit** (Settings → Limits) so you can never be surprised by a
   bill — e.g. a hard cap of $10.

## B.2 Tavily API key (web search)

1. Go to <https://app.tavily.com/> and sign up.
2. Your API key is shown on the dashboard. It starts with `tvly-`.
3. The **free tier includes 1,000 searches/month** — far more than the book
   needs. No credit card required for the free tier.

## B.3 Put the keys in your `.env` file

Never paste keys directly into source code. Instead:

```bash
# from the repo root
cp .env.example .env
```

Then open `.env` and replace the placeholders with your real keys:

```
OPENAI_API_KEY=sk-your-real-key-here
TAVILY_API_KEY=tvly-your-real-key-here
OPENAI_MODEL=gpt-4o-mini
```

`.env` is already in `.gitignore`, so it will never be committed. The
`python-dotenv` package (in `requirements.txt`) loads these values when the
scripts run — see `01_loading_env_vars.py`.

## B.4 Cost control

- This repo's examples use **`gpt-4o-mini`** (a cheap model) and tiny prompts.
  Running every example here costs **a few cents at most**.
- The book estimates **under $10 total** for all of its exercises.
- Tavily's free tier (1,000 searches/month) covers everything.
- **Always** set the OpenAI hard usage limit (B.1 step 5). It is your safety net.

## Verify your whole setup

From the repo root:

```bash
python3 check_environment.py
```

It checks Python, your venv, installed packages, and your `.env` keys.
