"""
01_http_concepts.py — HTTP and REST API concepts (no network needed).

RUN IT:
    python3 07_rest_api_and_http/01_http_concepts.py

WHAT YOU WILL LEARN
-------------------
This file is a guided EXPLANATION — it makes no network calls. It covers:
* What a URL is made of.
* HTTP methods (GET, POST, PUT, DELETE, PATCH).
* HTTP status codes (200, 404, 429, 500, ...).
* HTTP headers, and the Authorization header for API keys.
* Request and response bodies (JSON).
* What "REST API" actually means.

Read the printed output next to these comments.
"""


def section(title: str) -> None:
    print(f"\n{'=' * 68}\n{title}\n{'=' * 68}")


def main() -> None:
    # =======================================================================
    section("1. ANATOMY OF A URL")
    # =======================================================================
    print("""
    A URL identifies a resource on the web. Example:

        https://api.tavily.com/search?query=python&max_results=5
        \\___/   \\____________/\\_____/\\__________________________/
          |            |          |               |
        scheme       host       path         query string

    * scheme  : the protocol — almost always https (secure http).
    * host    : the server's domain name.
    * path    : which resource/endpoint you want.
    * query   : optional key=value pairs after '?', joined by '&'.
    """)

    # =======================================================================
    section("2. HTTP METHODS (the 'verb' of a request)")
    # =======================================================================
    methods = {
        "GET":    "Read data. Should not change anything. (e.g. fetch results)",
        "POST":   "Create something / send data. (e.g. ask the LLM a question)",
        "PUT":    "Replace an existing resource entirely.",
        "PATCH":  "Update part of an existing resource.",
        "DELETE": "Remove a resource.",
    }
    for method, meaning in methods.items():
        print(f"  {method:<7} {meaning}")
    print("\n  For AI agents you will mostly use GET (search) and POST (LLM calls).")

    # =======================================================================
    section("3. HTTP STATUS CODES (the result of a request)")
    # =======================================================================
    print("""
    The server replies with a 3-digit code. The first digit is the category:

      2xx  SUCCESS
        200 OK              the request worked
        201 Created         a new resource was created

      3xx  REDIRECTION
        301/302             the resource moved elsewhere

      4xx  CLIENT ERROR  (YOUR request was wrong — fix your code)
        400 Bad Request     malformed request body
        401 Unauthorized    missing or invalid API key
        403 Forbidden       key is valid but not allowed to do this
        404 Not Found       no such endpoint/resource
        429 Too Many Requests  rate limited — slow down / retry later

      5xx  SERVER ERROR  (the SERVER failed — usually retry)
        500 Internal Server Error
        502 Bad Gateway
        503 Service Unavailable

    RULE OF THUMB for agents:
      * 2xx -> use the response.
      * 4xx -> a bug in YOUR request (except 429); fix it, do not blindly retry.
      * 429 / 5xx -> transient; wait and retry (see file 04).
    """)

    # A tiny helper that classifies a code — the same logic you would use in code.
    def classify(code: int) -> str:
        if 200 <= code < 300:
            return "success"
        if 300 <= code < 400:
            return "redirect"
        if code == 429:
            return "rate-limited (retry after waiting)"
        if 400 <= code < 500:
            return "client error (fix your request)"
        if 500 <= code < 600:
            return "server error (retry later)"
        return "unknown"

    print("  Quick classification examples:")
    for code in [200, 301, 404, 429, 500]:
        print(f"    {code} -> {classify(code)}")

    # =======================================================================
    section("4. HTTP HEADERS")
    # =======================================================================
    print("""
    Headers are key:value metadata attached to a request or response.
    Common ones you will set or see:

      Content-Type : application/json   -> "my body is JSON"
      Accept       : application/json   -> "send me JSON back"
      Authorization: Bearer <API_KEY>   -> proves who you are
      User-Agent   : my-agent/1.0       -> identifies your client
      Retry-After  : 20                 -> server tells you when to retry

    The Authorization header is how you send an API key. For OpenAI it looks
    like:   Authorization: Bearer sk-xxxxxxxxxxxxxxxx
    """)

    # Example of building a headers dictionary in Python (no network call).
    example_api_key = "sk-EXAMPLE-not-a-real-key"
    headers = {
        "Authorization": f"Bearer {example_api_key}",
        "Content-Type": "application/json",
    }
    print("  A headers dict in Python:")
    for key, value in headers.items():
        print(f"    {key}: {value}")

    # =======================================================================
    section("5. REQUEST AND RESPONSE BODIES")
    # =======================================================================
    print("""
    POST/PUT/PATCH requests usually carry a BODY — the data you are sending.
    For modern APIs the body is JSON text. The response also has a body,
    again usually JSON.

    A request body sent to an LLM endpoint looks like:

        {
          "model": "gpt-4o-mini",
          "messages": [{"role": "user", "content": "Hello"}]
        }

    The response body comes back as JSON too, which your code parses into a
    Python dict (file 03 covers this in detail).
    """)

    # =======================================================================
    section("6. WHAT IS A 'REST API'?")
    # =======================================================================
    print("""
    REST is a STYLE of designing web APIs. A REST API:
      * exposes 'resources' identified by URLs,
      * uses HTTP methods as the verbs (GET to read, POST to create, ...),
      * is stateless — every request carries everything it needs (incl. the
        API key); the server remembers nothing between requests,
      * typically exchanges JSON.

    The OpenAI API and the Tavily API are both REST APIs. Once you understand
    'method + URL + headers + JSON body -> status code + JSON body', you
    understand how to call ANY of them.
    """)

    section("NEXT")
    print("  File 02 actually MAKES these requests from Python.")


if __name__ == "__main__":
    main()
