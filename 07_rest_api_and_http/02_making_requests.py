"""
02_making_requests.py — Making HTTP requests from Python.

RUN IT:
    python3 07_rest_api_and_http/02_making_requests.py

WHAT YOU WILL LEARN
-------------------
* How to make a GET request with the `requests` library.
* How to make a POST request with a JSON body.
* Query parameters, headers, and reading the response.
* How the official OpenAI/Tavily SDKs are just wrappers over this.

ABOUT NETWORK / PACKAGES
------------------------
This file shows the canonical `requests` code AND runs a live demo against a
free public test API. It uses the `http_helper` module so it works whether or
not `requests` is installed, and whether or not you are online. No API key,
no cost.
"""

# Import our fallback helper (see http_helper.py). It picks `requests` when
# available and `urllib` otherwise, behind one simple interface.
import http_helper


def section(title: str) -> None:
    print(f"\n{'=' * 68}\n{title}\n{'=' * 68}")


# A free, public, no-auth REST API that returns JSON — perfect for practice.
TEST_API = "https://jsonplaceholder.typicode.com"


def main() -> None:
    print(f"HTTP backend in use: {http_helper.BACKEND}")
    if not http_helper.HAVE_REQUESTS:
        print("(`requests` is not installed — install it with:")
        print("   pip install -r requirements.txt")
        print(" The demo still runs via the urllib fallback.)")

    # =======================================================================
    section("1. THE CANONICAL `requests` CODE (what the book uses)")
    # =======================================================================
    print('''
    With the `requests` library installed, a GET request is one line:

        import requests
        response = requests.get("https://api.example.com/items")

        print(response.status_code)   # e.g. 200
        print(response.text)          # raw body as a string
        data = response.json()        # body parsed into a dict/list

    A POST request with a JSON body:

        response = requests.post(
            "https://api.example.com/items",
            json={"name": "new item"},          # `json=` sets the body + header
            headers={"Authorization": "Bearer KEY"},
            timeout=10,                          # ALWAYS set a timeout
        )

    That is 90% of what you need. The rest of this file runs it for real.
    ''')

    # =======================================================================
    section("2. A LIVE GET REQUEST")
    # =======================================================================
    try:
        # Equivalent to: requests.get("https://.../todos/1")
        result = http_helper.http_get(f"{TEST_API}/todos/1")
        print(f"  GET {result.url}")
        print(f"  status code : {result.status_code}  (ok = {result.ok})")
        print(f"  raw body    : {result.text}")

        # .json() turns the JSON text into a Python dict.
        todo = result.json()
        print(f"  parsed dict : {todo}")
        print(f"  todo['title']: {todo['title']}")
    except Exception as error:
        # Wrapped so the script still completes if you are offline.
        print(f"  (network unavailable — skipping live GET: {error})")

    # =======================================================================
    section("3. A GET REQUEST WITH QUERY PARAMETERS")
    # =======================================================================
    # Query parameters filter or configure a request. With `requests` you pass
    # them as a dict:  requests.get(url, params={"userId": 1})
    # The helper does the same. The final URL becomes ".../posts?userId=1".
    try:
        result = http_helper.http_get(f"{TEST_API}/posts", params={"userId": 1})
        print(f"  GET {result.url}")
        print(f"  status code : {result.status_code}")
        posts = result.json()
        print(f"  got {len(posts)} posts for userId=1")
        if posts:
            print(f"  first post title: {posts[0]['title'][:50]}...")
    except Exception as error:
        print(f"  (network unavailable — skipping: {error})")

    # =======================================================================
    section("4. A LIVE POST REQUEST WITH A JSON BODY")
    # =======================================================================
    # POST sends data TO the server. This test API echoes back what you send,
    # plus an assigned id. An LLM call is structurally identical to this.
    try:
        new_post = {
            "title": "Build an AI Agent",
            "body": "Learning the prerequisites.",
            "userId": 1,
        }
        result = http_helper.http_post(f"{TEST_API}/posts", json_body=new_post)
        print(f"  POST {result.url}")
        print(f"  status code : {result.status_code}  (201 = Created)")
        created = result.json()
        print(f"  server response: {created}")
    except Exception as error:
        print(f"  (network unavailable — skipping live POST: {error})")

    # =======================================================================
    section("5. HOW THIS RELATES TO CALLING AN LLM")
    # =======================================================================
    print('''
    Calling the OpenAI API is exactly a POST request like the one above:

        POST https://api.openai.com/v1/chat/completions
        headers = {"Authorization": "Bearer sk-...",
                   "Content-Type": "application/json"}
        json    = {"model": "gpt-4o-mini",
                   "messages": [{"role": "user", "content": "Hi"}]}

    The official `openai` SDK (section 08) wraps this so you write
    `client.chat.completions.create(...)` instead of building the HTTP call
    by hand — but underneath, it is this same requests.post().
    ''')

    section("NEXT")
    print("  File 03 focuses on parsing the JSON that comes back.")


if __name__ == "__main__":
    main()
