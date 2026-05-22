# 02 — Control Flow

> **Book prerequisite:** *"Control flow structures like `if` statements and
> `for`/`while` loops."*

Control flow is how a program makes **decisions** (`if`) and **repeats work**
(`for`, `while`). An agent's core "reasoning loop" is literally a `while` loop with
`if` branches inside it — so this section is the skeleton of every agent.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_if_statements.py` | `if` / `elif` / `else`, comparison & boolean operators, truthiness |
| 2 | `02_for_loops.py` | Looping over sequences, `range()`, `enumerate()`, `zip()`, `break`/`continue` |
| 3 | `03_while_loops.py` | Condition-driven loops — the shape of an agent's main loop |
| 4 | `04_comprehensions.py` | List/dict/set comprehensions — concise transformations |
| 5 | `05_match_statement.py` | `match`/`case` — clean multi-way branching (Python 3.10+) |

## How to run

```bash
python3 02_control_flow/01_if_statements.py
python3 02_control_flow/02_for_loops.py
python3 02_control_flow/03_while_loops.py
python3 02_control_flow/04_comprehensions.py
python3 02_control_flow/05_match_statement.py
```

## The big idea: indentation IS the syntax

Python has no `{ }` braces and no `end` keyword. A block of code "belongs to" an
`if` or a loop purely because it is **indented** underneath it. The standard is
**4 spaces** per level. Mixing tabs and spaces causes errors — let your editor
insert spaces.

```python
if ready:
    print("this line is inside the if")   # indented -> belongs to the if
print("this line always runs")            # not indented -> outside the if
```

## Why this matters for AI agents

A ReAct-style agent loop looks like:

```python
while not done:                 # keep going until the task is finished
    thought = llm.think()       # decide what to do
    if thought.needs_tool:      # branch on the decision
        result = run_tool(...)
    else:
        done = True
```

Every keyword in that snippet is taught in this section.
