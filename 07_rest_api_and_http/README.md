# 07 — REST APIs and HTTP

> **Book prerequisite:** *"Basic understanding of REST API concepts and HTTP
> requests."*

An AI agent talks to the outside world through **web APIs**: the OpenAI API to
think, the Tavily API to search. Both are **REST APIs** accessed over **HTTP**.
This section teaches you how HTTP works and how to call an API from Python.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_http_concepts.py` | HTTP methods, status codes, headers, URLs, REST — concepts only |
| 2 | `02_making_requests.py` | GET/POST with the `requests` library, query params, headers |
| 3 | `03_working_with_json.py` | Parsing JSON responses, navigating nested data safely |
| 4 | `04_error_handling_for_apis.py` | Timeouts, status-code checks, retries — robust API calls |

## How to run

```bash
python3 07_rest_api_and_http/01_http_concepts.py
python3 07_rest_api_and_http/02_making_requests.py
python3 07_rest_api_and_http/03_working_with_json.py
python3 07_rest_api_and_http/04_error_handling_for_apis.py
```

### A note on packages and the network

- These scripts **prefer the `requests` library** (the de-facto standard, and
  what the book uses). Install it with `pip install -r requirements.txt`.
- If `requests` is **not** installed, the scripts **automatically fall back** to
  `urllib` from the standard library — so they still run.
- The live-network demos call a free public test API
  (`jsonplaceholder.typicode.com`). If you are **offline**, the scripts detect
  the failure, print a note, and continue. **Nothing here needs an API key and
  nothing costs money.**

## The mental model

```
   YOUR PYTHON CODE                          A WEB SERVER
   ----------------                          ------------
   requests.get(url)   ---- HTTP request --->   receives it
                                                does work
   response object     <--- HTTP response ---   sends JSON back
   response.json()
```

An HTTP **request** has: a method (GET/POST/...), a URL, headers, and an optional
body. An HTTP **response** has: a status code (200, 404, ...), headers, and a body
(usually JSON). That is the whole protocol, in two sentences.

## Why this matters for AI agents

Calling the OpenAI API is just an HTTP POST:

```
POST https://api.openai.com/v1/chat/completions
Headers: Authorization: Bearer <your-key>
Body (JSON): {"model": "...", "messages": [...]}
```

The official SDK (section 08) wraps this for you — but understanding the raw
HTTP underneath means you can debug it when something goes wrong.
