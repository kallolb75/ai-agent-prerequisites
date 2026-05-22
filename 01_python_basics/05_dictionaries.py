"""
05_dictionaries.py — Dictionaries: key -> value mappings.

RUN IT:
    python3 01_python_basics/05_dictionaries.py

WHY DICTIONARIES MATTER FOR AGENTS
----------------------------------
THIS IS THE MOST IMPORTANT CONTAINER IN THE WHOLE BOOK.
Every JSON object — every API request body, every API response, every chat
message you send to an LLM — is a dictionary. For example, a single message:

    {"role": "user", "content": "Hello"}

WHAT YOU WILL LEARN
-------------------
* Creating dictionaries and reading values by key.
* Adding, updating, and deleting entries.
* Safe access with .get() so missing keys don't crash your program.
* Looping over keys, values, and items.
* Nested dictionaries — the shape of real API data.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. CREATING DICTIONARIES
    # =======================================================================
    # Curly braces, with `key: value` pairs separated by commas.
    # Keys are usually strings. Values can be anything.
    section("Creating dictionaries")

    message = {
        "role": "user",
        "content": "What is an AI agent?",
    }
    print("message =", message)
    print("type    =", type(message))

    empty = {}                            # an empty dictionary
    print("empty   =", empty, " length:", len(empty))

    # =======================================================================
    # 2. READING VALUES
    # =======================================================================
    section("Reading values")

    # Square brackets with the KEY (not a number index) get the value.
    print('message["role"]    =', message["role"])
    print('message["content"] =', message["content"])

    # Asking for a key that does NOT exist raises a KeyError and crashes.
    # The SAFE way is .get(), which returns None (or a default) instead.
    print('message.get("role")            =', message.get("role"))
    print('message.get("missing")         =', message.get("missing"))
    print('message.get("missing", "N/A")  =', message.get("missing", "N/A"))

    # Test whether a key exists with the `in` operator.
    print('"role" in message     ->', "role" in message)
    print('"tokens" in message   ->', "tokens" in message)

    # =======================================================================
    # 3. ADDING, UPDATING, DELETING
    # =======================================================================
    # Dictionaries are mutable — change them freely.
    section("Modifying a dictionary")

    config = {"model": "gpt-4o-mini"}
    print("start:           ", config)

    config["temperature"] = 0.7        # key does not exist yet -> ADDS it
    print("after add:       ", config)

    config["model"] = "gpt-4o"         # key already exists -> UPDATES it
    print("after update:    ", config)

    # .update() merges in several keys at once from another dict.
    config.update({"max_tokens": 500, "temperature": 0.2})
    print("after .update(): ", config)

    removed = config.pop("max_tokens") # remove a key, return its value
    print("pop returned:    ", removed)
    print("after pop:       ", config)

    # =======================================================================
    # 4. LOOPING OVER A DICTIONARY
    # =======================================================================
    section("Looping")

    scores = {"search": 3, "calculator": 1, "summarise": 2}

    # Looping directly gives you the KEYS.
    print("keys:")
    for key in scores:
        print("  ", key)

    # .values() gives the values; .items() gives (key, value) PAIRS.
    print("values:", list(scores.values()))

    print("key/value pairs:")
    for tool, count in scores.items():
        print(f"   {tool} was used {count} time(s)")

    # =======================================================================
    # 5. NESTED DICTIONARIES — THE SHAPE OF REAL API DATA
    # =======================================================================
    # A dictionary whose values are themselves dicts/lists. This is exactly
    # how a (simplified) OpenAI chat response looks.
    section("Nested dictionaries (a mock LLM response)")

    api_response = {
        "id": "resp_123",
        "model": "gpt-4o-mini",
        "usage": {                       # a dict inside a dict
            "prompt_tokens": 12,
            "completion_tokens": 8,
            "total_tokens": 20,
        },
        "choices": [                     # a LIST of dicts inside the dict
            {
                "index": 0,
                "message": {"role": "assistant", "content": "An agent acts on goals."},
            }
        ],
    }

    # To dig in, chain the lookups left to right, one level at a time.
    print("model        :", api_response["model"])
    print("total tokens :", api_response["usage"]["total_tokens"])

    # choices is a LIST -> use [0] -> then it is a dict -> use ["message"] ...
    first_choice = api_response["choices"][0]
    answer_text = first_choice["message"]["content"]
    print("answer text  :", answer_text)

    # The SAFE way to dig into data that might be missing pieces:
    safe_answer = (
        api_response
        .get("choices", [{}])[0]          # default to a list with one empty dict
        .get("message", {})              # default to an empty dict
        .get("content", "(no content)")  # default text if content is absent
    )
    print("safe answer  :", safe_answer)

    # =======================================================================
    # 6. A CONVERSATION = A LIST OF MESSAGE DICTIONARIES
    # =======================================================================
    # This combines section 04 (lists) and this file. Memorise this shape.
    section("A conversation history")

    conversation = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hi!"},
        {"role": "assistant", "content": "Hello! How can I help?"},
    ]
    for i, msg in enumerate(conversation):
        print(f"  [{i}] {msg['role']:>9}: {msg['content']}")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # tool_call = {"name": "web_search", "arguments": {"query": "python news"}}
    # print("Tool name:", tool_call["name"])
    # print("Query    :", tool_call["arguments"]["query"])
    # print("Has 'id'?", "id" in tool_call)


if __name__ == "__main__":
    main()
    your_turn()
