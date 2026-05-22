"""
http_helper.py — a tiny GET/POST helper used by the section 07 demos.

WHY THIS FILE EXISTS
--------------------
The book (and the real world) uses the third-party `requests` library. But this
repo's section-07 examples should run even BEFORE you `pip install requests`.

So this helper does one job: make an HTTP request using `requests` IF it is
installed, and otherwise fall back to `urllib` from the standard library. The
teaching files (02, 03, 04) show you the real `requests` code; they call this
helper only to perform a live round-trip so the demo actually runs.

This file is a MODULE — it is imported by the other files, not run directly.
It also doubles as a worked example of the "optional dependency" pattern.
"""

import json as _json
import urllib.request
import urllib.parse
import urllib.error

# --- The "optional dependency" pattern ------------------------------------
# Try to import `requests`. If it is not installed, ImportError is raised; we
# catch it and remember that fact in a flag instead of crashing.
try:
    import requests  # type: ignore
    HAVE_REQUESTS = True
except ImportError:
    requests = None  # type: ignore
    HAVE_REQUESTS = False


# How requests were made — handy for the demos to print.
BACKEND = "requests library" if HAVE_REQUESTS else "urllib (stdlib fallback)"


class HTTPResult:
    """
    A minimal, uniform result object so callers do not care which backend ran.

    Attributes:
        status_code : the HTTP status integer (200, 404, ...)
        text        : the raw response body as a string
        url         : the final URL that was fetched
    """

    def __init__(self, status_code: int, text: str, url: str) -> None:
        self.status_code = status_code
        self.text = text
        self.url = url

    @property
    def ok(self) -> bool:
        """True for any 2xx status code."""
        return 200 <= self.status_code < 300

    def json(self):
        """Parse the body text as JSON into a Python object (dict/list)."""
        return _json.loads(self.text)

    def __repr__(self) -> str:
        return f"HTTPResult(status_code={self.status_code}, url={self.url!r})"


def http_get(url: str, params: dict | None = None, timeout: float = 10.0) -> HTTPResult:
    """
    Perform an HTTP GET request.

    `params` is a dict of query-string parameters; it is appended to the URL
    as ?key=value&key=value with proper URL-encoding.
    """
    if params:
        # urlencode turns {"q": "a b"} into "q=a+b" (spaces/specials escaped).
        url = f"{url}?{urllib.parse.urlencode(params)}"

    if HAVE_REQUESTS:
        # The real `requests` path — this is what the book uses.
        response = requests.get(url, timeout=timeout)
        return HTTPResult(response.status_code, response.text, response.url)

    # --- stdlib fallback ---------------------------------------------------
    request = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
            return HTTPResult(response.status, body, url)
    except urllib.error.HTTPError as error:
        # urllib raises on 4xx/5xx; `requests` does not. Normalise the
        # behaviour so callers always just inspect .status_code themselves.
        body = error.read().decode("utf-8", errors="replace")
        return HTTPResult(error.code, body, url)


def http_post(
    url: str,
    json_body: dict | None = None,
    headers: dict | None = None,
    timeout: float = 10.0,
) -> HTTPResult:
    """
    Perform an HTTP POST request with a JSON body.

    `json_body` is a Python dict that gets serialised to JSON text.
    `headers` is an optional dict of extra HTTP headers.
    """
    headers = dict(headers or {})

    if HAVE_REQUESTS:
        # `requests` serialises the dict to JSON for you when you pass `json=`.
        response = requests.post(url, json=json_body, headers=headers, timeout=timeout)
        return HTTPResult(response.status_code, response.text, response.url)

    # --- stdlib fallback ---------------------------------------------------
    data = _json.dumps(json_body or {}).encode("utf-8")
    headers.setdefault("Content-Type", "application/json")
    request = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
            return HTTPResult(response.status, body, url)
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        return HTTPResult(error.code, body, url)


if __name__ == "__main__":
    print("http_helper.py is a module imported by the other section-07 files.")
    print(f"Active HTTP backend: {BACKEND}")
    print("Run, for example:  python3 07_rest_api_and_http/02_making_requests.py")
