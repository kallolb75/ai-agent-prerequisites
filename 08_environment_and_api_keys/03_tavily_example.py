"""
03_tavily_example.py — Calling the Tavily web-search API.

RUN IT:
    python3 08_environment_and_api_keys/03_tavily_example.py

WHAT YOU WILL LEARN
-------------------
* What Tavily is and why agents need web search.
* The structure of a Tavily search call with the `tavily-python` SDK.
* Reading the search results out of the response.

WHY SEARCH MATTERS FOR AGENTS
-----------------------------
An LLM only knows what it was trained on — it has no live information. A
"research agent" gets current facts by calling a search API (Tavily), reading
the results, and feeding them back to the LLM. Tavily is built for exactly this
LLM-agent use case.

SAFE BY DEFAULT
---------------
Like file 02, this script makes a REAL call only if the `tavily-python` package
is installed AND your TAVILY_API_KEY is set. Otherwise it runs in DEMO MODE with
no network call. Tavily's free tier (1,000 searches/month) easily covers all
book exercises.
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
        pass


def show_canonical_code() -> None:
    """Print the standard Tavily SDK code."""
    print('''
    The canonical Tavily search call looks like this:

        from tavily import TavilyClient

        client = TavilyClient(api_key="tvly-your-key")

        response = client.search(
            query="latest news about AI agents",
            max_results=3,            # how many results to return
            search_depth="basic",     # "basic" is cheaper/faster than "advanced"
        )

        # `response` is a dict. The hits are under the "results" key:
        for hit in response["results"]:
            print(hit["title"])       # the page title
            print(hit["url"])         # the page URL
            print(hit["content"])     # a relevant text snippet

    The result is a dictionary — exactly the JSON-shaped data from section 07.
    An agent would feed those snippets back into an LLM prompt as context.
    ''')


def run_demo_mode(reason: str) -> None:
    """Explain what would happen, without making a network call."""
    section("RUNNING IN DEMO MODE")
    print(f"  Reason: {reason}\n")
    show_canonical_code()
    print("  To run this for REAL:")
    print("    1. pip install -r requirements.txt")
    print("    2. cp .env.example .env   (then paste your real TAVILY_API_KEY)")
    print("    3. re-run this script")
    print("\n  A simulated response (the shape the real call returns):")

    # A realistic mock so you can practise reading the structure offline.
    mock_response = {
        "query": "what is an AI agent",
        "results": [
            {
                "title": "AI Agents Explained",
                "url": "https://example.com/ai-agents",
                "content": "An AI agent perceives its environment and acts to "
                           "reach goals, often using an LLM plus tools.",
                "score": 0.94,
            },
            {
                "title": "Building Agents from Scratch",
                "url": "https://example.com/build-agents",
                "content": "Agents combine reasoning, memory, and tool use in "
                           "a loop until a task is complete.",
                "score": 0.88,
            },
        ],
    }
    print(f"    query: {mock_response['query']!r}")
    for i, hit in enumerate(mock_response["results"], start=1):
        print(f"    result {i}: {hit['title']}  (score {hit['score']})")
        print(f"              {hit['url']}")
        print(f"              {hit['content']}")


def run_real_call() -> None:
    """Make ONE real Tavily search."""
    section("MAKING A REAL TAVILY SEARCH CALL")
    from tavily import TavilyClient

    api_key = os.getenv("TAVILY_API_KEY", "")
    client = TavilyClient(api_key=api_key)

    query = "what is an AI agent"
    print(f"  query: {query!r}")
    print("  searching (max_results=3, search_depth='basic')...")

    try:
        response = client.search(query=query, max_results=3, search_depth="basic")
    except Exception as error:
        print(f"\n  The search failed: {type(error).__name__}")
        print(f"  {error}")
        print("\n  Check: is your TAVILY_API_KEY valid? are you online?")
        return

    # `response` is a dict; the hits live under "results" (a list of dicts).
    results = response.get("results", [])
    print(f"\n  SUCCESS. Got {len(results)} result(s):")
    for i, hit in enumerate(results, start=1):
        print(f"\n  result {i}:")
        print(f"    title  : {hit.get('title')}")
        print(f"    url    : {hit.get('url')}")
        snippet = (hit.get("content") or "")[:140]
        print(f"    snippet: {snippet}...")


def main() -> None:
    section("Tavily API — giving your agent live web search")
    load_environment()

    # Is the `tavily-python` package installed? (import name is `tavily`.)
    try:
        import tavily  # noqa: F401
        have_package = True
    except ImportError:
        have_package = False

    # Is a real API key configured?
    api_key = os.getenv("TAVILY_API_KEY", "")
    have_key = bool(api_key) and "replace-with-your-real" not in api_key

    print(f"  tavily-python package installed: {have_package}")
    print(f"  TAVILY_API_KEY configured      : {have_key}")

    if have_package and have_key:
        run_real_call()
    elif not have_package:
        run_demo_mode("the `tavily-python` package is not installed")
    else:
        run_demo_mode("no real TAVILY_API_KEY found in your environment / .env")

    # =======================================================================
    section("HOW SEARCH FITS INTO AN AGENT")
    # =======================================================================
    print("""
    A research agent's loop:
      1. User asks a question needing current information.
      2. Agent calls Tavily search -> gets result snippets (the code above).
      3. Agent inserts those snippets into an LLM prompt as 'context'.
      4. LLM writes an answer grounded in that fresh, real information.

    You will build exactly this in the book. The mini-agent in section 09 of
    this repo sketches the loop using offline mock tools.
    """)


if __name__ == "__main__":
    main()
