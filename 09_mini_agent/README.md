# 09 — Mini Agent (Capstone)

This is the payoff. `mini_agent.py` is a **tiny, complete AI agent** that ties
together *every* prerequisite from sections 01–08 into one working program.

It runs **completely offline** — no API key, no packages, no cost. The "brain"
is a small rule-based **mock LLM** standing in for a real model, so you can see
the agent *architecture* clearly without any external dependency.

## How to run

```bash
python3 09_mini_agent/mini_agent.py
```

It runs several example tasks and prints each step of the agent's reasoning loop.

## What it demonstrates

| Prerequisite section | Where it shows up in `mini_agent.py` |
| --- | --- |
| 01 — data structures | messages are **dicts**; history is a **list**; tool registry is a **dict** |
| 02 — control flow | the agent's main **`while` loop** with `if`/`elif` branching |
| 03 — functions | every tool is a **function**; helpers everywhere; **type hints** throughout |
| 04 — OOP | `Tool`, `MockLLM`, and `Agent` are **classes**; `Decision` is a `@dataclass` |
| 05 — error handling | custom `AgentError`; tools run inside `try`/`except` |
| 06 — modules | uses stdlib (`ast`, `operator`); `if __name__ == "__main__"` |
| 07 — REST/JSON | the message + decision shapes mirror real **JSON API** payloads |
| 08 — API keys | a clearly-marked spot where a **real LLM call** would replace the mock |

## The agent loop (the "ReAct" pattern)

```
        ┌─────────────────────────────────────────┐
        │  receive a task                         │
        └───────────────────┬─────────────────────┘
                            ▼
        ┌─────────────────────────────────────────┐
   ┌───►│  THINK : the LLM decides the next move   │
   │    └───────────────────┬─────────────────────┘
   │                        ▼
   │              tool call? ──── yes ──┐
   │                  │ no              ▼
   │                  │      ┌──────────────────────┐
   │                  │      │  ACT : run the tool   │
   │                  │      └──────────┬───────────┘
   │                  │                 ▼
   │                  │      ┌──────────────────────┐
   └──────────────────┼──────┤ OBSERVE : feed result│
                      │      │ back into the loop    │
                      ▼      └──────────────────────┘
        ┌─────────────────────────────────────────┐
        │  produce the final answer               │
        └─────────────────────────────────────────┘
```

A safety counter (`max_steps`) guarantees the loop always terminates — the same
pattern you saw in `02_control_flow/03_while_loops.py`.

## From this mini agent to the book's real agent

The **only** conceptual change the book makes is in one method: replace the
`MockLLM.decide()` rule-based logic with a real call to the OpenAI API
(`client.chat.completions.create(...)`, exactly as shown in
`08_environment_and_api_keys/02_openai_example.py`). The loop, the tools, the
memory, the error handling — all of that architecture stays the same.

Read the code top to bottom: it is commented as a final review of the whole repo.
