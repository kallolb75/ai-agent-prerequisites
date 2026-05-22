"""
03_working_with_json.py — Reading and navigating JSON API responses.

RUN IT:
    python3 07_rest_api_and_http/03_working_with_json.py

WHAT YOU WILL LEARN
-------------------
* What JSON is and how it maps onto Python types.
* json.loads / json.dumps for converting text <-> Python objects.
* Safely digging into deeply nested API responses.
* The exact shape of a real OpenAI chat-completion response.

This file mostly uses hard-coded sample data so it always runs, with one
optional live call at the end.
"""

import json
import http_helper


def section(title: str) -> None:
    print(f"\n{'=' * 68}\n{title}\n{'=' * 68}")


def main() -> None:
    # =======================================================================
    section("1. WHAT IS JSON?")
    # =======================================================================
    print("""
    JSON (JavaScript Object Notation) is a TEXT format for structured data.
    It is how virtually every web API sends and receives data.

    JSON type        <->  Python type
    -----------------------------------
    object {..}      <->  dict
    array  [..]      <->  list
    string "abc"     <->  str
    number 42 / 3.1  <->  int / float
    true / false     <->  True / False
    null             <->  None

    The `json` module converts between JSON TEXT and Python OBJECTS.
    """)

    # =======================================================================
    section("2. json.loads — JSON TEXT -> PYTHON OBJECT")
    # =======================================================================
    # Note: this is a STRING (text). Mind the lowercase true and null —
    # that is JSON syntax, not Python.
    json_text = '''
    {
        "id": "chatcmpl-123",
        "model": "gpt-4o-mini",
        "stream": false,
        "error": null,
        "usage": {"prompt_tokens": 9, "completion_tokens": 12, "total_tokens": 21}
    }
    '''
    data = json.loads(json_text)          # parse the text
    print("  type after json.loads():", type(data).__name__)
    print("  data['model']          :", data["model"])
    print("  data['stream']         :", data["stream"], "(JSON false -> Python False)")
    print("  data['error']          :", data["error"], "(JSON null  -> Python None)")
    print("  data['usage']          :", data["usage"], "(nested object -> dict)")

    # =======================================================================
    section("3. json.dumps — PYTHON OBJECT -> JSON TEXT")
    # =======================================================================
    request_body = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello"}],
        "temperature": 0.7,
    }
    compact = json.dumps(request_body)
    pretty = json.dumps(request_body, indent=2)
    print("  compact (what you send over the wire):")
    print("   ", compact)
    print("  pretty (indent=2, nice for humans/debugging):")
    for line in pretty.splitlines():
        print("   ", line)

    # =======================================================================
    section("4. NAVIGATING A REAL OPENAI RESPONSE")
    # =======================================================================
    # This is the (slightly trimmed) shape of an actual chat-completion reply.
    # Memorise the PATH to the answer: choices -> [0] -> message -> content.
    openai_response = {
        "id": "chatcmpl-abc123",
        "object": "chat.completion",
        "model": "gpt-4o-mini",
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": "An AI agent pursues goals using tools and an LLM.",
                },
                "finish_reason": "stop",
            }
        ],
        "usage": {"prompt_tokens": 14, "completion_tokens": 11, "total_tokens": 25},
    }

    # Step through the nesting one level at a time so the path is obvious.
    choices = openai_response["choices"]      # a LIST
    first = choices[0]                        # a DICT (the first choice)
    message = first["message"]                # a DICT
    answer = message["content"]               # finally, the STRING we want

    print("  openai_response['choices']            -> a list of", len(choices))
    print("  ...['choices'][0]['message']['content']:")
    print("   ", answer)
    print("  token usage:", openai_response["usage"]["total_tokens"], "total")

    # The whole path written as one chained expression (what you usually write):
    answer_oneliner = openai_response["choices"][0]["message"]["content"]
    print("  one-liner gives the same result:", answer_oneliner == answer)

    # =======================================================================
    section("5. SAFE ACCESS — when fields might be MISSING")
    # =======================================================================
    # Real responses are not always perfect. Using [] on a missing key crashes
    # with KeyError. .get() returns a default instead. Build a safe extractor.
    def extract_answer(response: dict) -> str:
        """Pull the assistant's text out of a response, tolerating gaps."""
        choices = response.get("choices", [])
        if not choices:
            return "(no choices in response)"
        message = choices[0].get("message", {})
        return message.get("content", "(no content)")

    print("  good response  ->", extract_answer(openai_response))
    print("  empty response ->", extract_answer({}))
    print("  partial resp.  ->", extract_answer({"choices": [{}]}))

    # A KeyError demonstration — caught so the script keeps running.
    try:
        _ = openai_response["this_key_does_not_exist"]
    except KeyError as error:
        print(f"  using [] on a missing key raises KeyError: {error}")

    # =======================================================================
    section("6. OPTIONAL — PARSE A LIVE RESPONSE")
    # =======================================================================
    try:
        result = http_helper.http_get("https://jsonplaceholder.typicode.com/users/1")
        user = result.json()                  # .json() calls json.loads for you
        print(f"  fetched user: {user['name']}")
        # Nested navigation on real data:
        print(f"  city        : {user['address']['city']}")
        print(f"  company     : {user['company']['name']}")
    except Exception as error:
        print(f"  (network unavailable — skipping live parse: {error})")

    section("NEXT")
    print("  File 04 covers what to do when an API request FAILS.")


if __name__ == "__main__":
    main()
