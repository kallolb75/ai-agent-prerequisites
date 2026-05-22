"""
mini_agent.py — A tiny, complete AI agent that uses EVERY prerequisite.

RUN IT:
    python3 09_mini_agent/mini_agent.py

WHAT THIS IS
------------
A working "agent" in ~300 lines of plain Python. It runs OFFLINE: the LLM
"brain" is a small rule-based MockLLM standing in for a real model, so there is
no API key, no package install, and no cost. The point is the ARCHITECTURE —
the think/act/observe loop, tools, memory, and error handling that the book's
real agent also uses.

HOW IT MAPS TO THE PREREQUISITES
--------------------------------
  section 01  dicts (messages), lists (history), dict (tool registry)
  section 02  the main `while` loop with if/elif branching
  section 03  tools are functions; type hints throughout
  section 04  Tool / MockLLM / Agent classes; Decision dataclass
  section 05  custom AgentError; tools wrapped in try/except
  section 06  stdlib modules (ast, operator); the __main__ guard
  section 07  message/decision shapes mirror real JSON API payloads
  section 08  one clearly-marked spot where a REAL LLM call would go

Read it top to bottom as a final review of the whole repository.
"""

from __future__ import annotations

import ast
import operator
from dataclasses import dataclass, field


# ===========================================================================
# PART 1 — A CUSTOM EXCEPTION  (section 05)
# ===========================================================================
class AgentError(Exception):
    """Raised for any problem inside the agent."""


# ===========================================================================
# PART 2 — THE TOOLS  (section 03: functions)
# ===========================================================================
# Each tool is a plain function: it takes one string argument and returns a
# string result. Keeping a uniform signature lets the agent call any tool the
# same way.

# Map AST node types to real arithmetic operations. This lets us evaluate math
# WITHOUT the dangerous built-in eval() (see section 07's warning about eval).
_SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def tool_calculator(expression: str) -> str:
    """Safely evaluate a basic arithmetic expression (e.g. '12 * 8 + 4')."""

    def evaluate(node: ast.AST) -> float:
        # A literal number, e.g. 12 or 3.5
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        # A binary operation, e.g. a + b
        if isinstance(node, ast.BinOp):
            op = _SAFE_OPERATORS.get(type(node.op))
            if op is None:
                raise AgentError("unsupported operator in expression")
            return op(evaluate(node.left), evaluate(node.right))
        # A unary operation, e.g. -a
        if isinstance(node, ast.UnaryOp):
            op = _SAFE_OPERATORS.get(type(node.op))
            if op is None:
                raise AgentError("unsupported unary operator")
            return op(evaluate(node.operand))
        raise AgentError(f"cannot evaluate expression part: {ast.dump(node)}")

    # Parsing failures (e.g. "12 +") become a clear AgentError.
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as error:
        raise AgentError(f"not a valid arithmetic expression: {expression!r}") from error

    # Evaluation failures: report division by zero precisely; let AgentError
    # raised inside evaluate() (unsupported operators) propagate unchanged.
    try:
        result = evaluate(tree.body)
    except ZeroDivisionError as error:
        raise AgentError("division by zero is not allowed") from error

    # Show 24 instead of 24.0 when the result is a whole number.
    if isinstance(result, float) and result.is_integer():
        result = int(result)
    return f"{expression} = {result}"


def tool_word_count(text: str) -> str:
    """Count the words and characters in a piece of text."""
    words = len(text.split())
    chars = len(text)
    return f"'{text}' has {words} word(s) and {chars} character(s)"


def tool_reverse(text: str) -> str:
    """Reverse a piece of text."""
    return f"reversed: {text[::-1]}"


def tool_uppercase(text: str) -> str:
    """Convert text to upper case."""
    return f"uppercased: {text.upper()}"


# ===========================================================================
# PART 3 — THE Tool CLASS AND REGISTRY  (section 04: OOP, section 01: dict)
# ===========================================================================
class Tool:
    """Wraps a tool function together with its name and description."""

    def __init__(self, name: str, description: str, func) -> None:
        self.name = name
        self.description = description
        self.func = func               # the function object (section 03)

    def run(self, argument: str) -> str:
        """Execute the wrapped function on `argument`."""
        return self.func(argument)

    def __repr__(self) -> str:
        return f"Tool({self.name!r})"


def build_tool_registry() -> dict[str, Tool]:
    """Return the agent's toolbox: a dict mapping tool name -> Tool object."""
    tools = [
        Tool("calculator", "Evaluate an arithmetic expression", tool_calculator),
        Tool("word_count", "Count words/characters in text", tool_word_count),
        Tool("reverse", "Reverse a piece of text", tool_reverse),
        Tool("uppercase", "Convert text to upper case", tool_uppercase),
    ]
    # A dictionary keyed by name gives instant lookup by tool name.
    return {tool.name: tool for tool in tools}


# ===========================================================================
# PART 4 — THE LLM DECISION  (section 04: @dataclass)
# ===========================================================================
@dataclass
class Decision:
    """
    One decision produced by the 'LLM'. It is either:
      * a tool call  -> kind="tool", with tool_name + tool_input set, or
      * a final answer -> kind="final", with answer set.
    `thought` is the reasoning text, like the 'Thought:' line in a ReAct trace.
    """
    kind: str                      # "tool" or "final"
    thought: str
    tool_name: str | None = None
    tool_input: str | None = None
    answer: str | None = None


# ===========================================================================
# PART 5 — THE MOCK LLM  (the ONLY part the book replaces with a real API call)
# ===========================================================================
class MockLLM:
    """
    A stand-in for a real large language model.

    A REAL agent sends the task + history to an LLM and the LLM returns the next
    Decision. Here we fake that with simple keyword rules so the demo runs
    offline. In the book, the body of `decide()` becomes a call to:

        client.chat.completions.create(model=..., messages=...)

    ...and the JSON it returns is parsed into a Decision. Everything ELSE in
    this file — the loop, tools, memory, errors — stays exactly the same.
    """

    def decide(self, task: str, scratchpad: list[str]) -> Decision:
        """Look at the task and what has happened so far, choose the next step."""
        # If a tool has already run, its result is on the scratchpad. A real
        # LLM would now read that observation and write a final answer.
        observation = self._last_observation(scratchpad)
        if observation is not None:
            return Decision(
                kind="final",
                thought="I have the tool result; I can answer now.",
                answer=f"Done. The tool reported: {observation}",
            )

        # No tool has run yet — decide which tool the task needs.
        lowered = task.lower()

        # Rule 1: arithmetic -> calculator.
        if any(symbol in task for symbol in "+-*/") and any(ch.isdigit() for ch in task):
            expression = self._extract_expression(task)
            return Decision(
                kind="tool",
                thought="This looks like a math problem; I will use the calculator.",
                tool_name="calculator",
                tool_input=expression,
            )

        # Rule 2: explicit "reverse ..." request.
        if "reverse" in lowered:
            return Decision(
                kind="tool",
                thought="The user wants text reversed.",
                tool_name="reverse",
                tool_input=self._target_text(task, "reverse", "the text", "please"),
            )

        # Rule 3: "uppercase" / "shout".
        if "uppercase" in lowered or "shout" in lowered:
            return Decision(
                kind="tool",
                thought="The user wants the text in upper case.",
                tool_name="uppercase",
                tool_input=self._target_text(task, "uppercase", "shout", "this"),
            )

        # Rule 4: "how many words" / "word count" / "count".
        if "word" in lowered or "count" in lowered or "how long" in lowered:
            return Decision(
                kind="tool",
                thought="The user wants a word/character count.",
                tool_name="word_count",
                tool_input=self._target_text(task, "count the words in",
                                             "word count", "how many words in",
                                             "count"),
            )

        # Nothing matched — answer directly without a tool.
        return Decision(
            kind="final",
            thought="No tool is needed for this; I will answer directly.",
            answer="I can help with math, reversing text, uppercasing, and word counts.",
        )

    # --- small private helpers (the leading _ signals 'internal use') ------
    @staticmethod
    def _last_observation(scratchpad: list[str]) -> str | None:
        """Return the most recent tool observation from the scratchpad, if any."""
        for entry in reversed(scratchpad):
            if entry.startswith("Observation: "):
                return entry[len("Observation: "):]
        return None

    @staticmethod
    def _extract_expression(task: str) -> str:
        """Keep only characters that belong in an arithmetic expression."""
        allowed = set("0123456789+-*/(). ")
        return "".join(ch for ch in task if ch in allowed).strip()

    @staticmethod
    def _target_text(task: str, *keywords: str) -> str:
        """
        Pull the text the user wants a tool to act on.

        If the task contains a colon (e.g. "reverse this: hello"), the payload
        is whatever follows the first colon. Otherwise we strip the instruction
        keywords and keep the remainder.
        """
        if ":" in task:
            return task.split(":", 1)[1].strip() or task

        text = task
        for keyword in keywords:
            lowered = text.lower()                 # case-insensitive removal
            if keyword in lowered:
                start = lowered.index(keyword)
                text = text[:start] + text[start + len(keyword):]
        return text.strip(" '\"").strip() or task


# ===========================================================================
# PART 6 — THE AGENT  (section 04: OOP; section 02: the while loop)
# ===========================================================================
@dataclass
class Agent:
    """An agent: a brain (LLM) + a toolbox + memory + a reasoning loop."""

    llm: MockLLM
    tools: dict[str, Tool]
    max_steps: int = 5                        # safety limit (section 02)
    history: list[dict[str, str]] = field(default_factory=list)

    def run(self, task: str, verbose: bool = True) -> str:
        """Run the think -> act -> observe loop until an answer is produced."""
        if verbose:
            print(f"\n{'#' * 68}")
            print(f"# TASK: {task}")
            print(f"{'#' * 68}")

        # `scratchpad` is the working notes for THIS task: thoughts, actions,
        # and observations. A real agent sends this to the LLM each step.
        scratchpad: list[str] = []
        # `history` keeps a record across tasks — like a chat-message list.
        self.history.append({"role": "user", "content": task})

        step = 0
        # ----- THE MAIN AGENT LOOP (section 02: while + a safety counter) ---
        while step < self.max_steps:
            step += 1

            # --- THINK -----------------------------------------------------
            # In the BOOK, this single line becomes a real OpenAI API call.
            decision = self.llm.decide(task, scratchpad)
            if verbose:
                print(f"\n[step {step}] THINK : {decision.thought}")
            scratchpad.append(f"Thought: {decision.thought}")

            # --- Is the agent finished? ------------------------------------
            if decision.kind == "final":
                answer = decision.answer or "(no answer)"
                if verbose:
                    print(f"[step {step}] ANSWER: {answer}")
                self.history.append({"role": "assistant", "content": answer})
                return answer

            # --- ACT : run the requested tool ------------------------------
            if decision.kind == "tool":
                tool_name = decision.tool_name or ""
                tool_input = decision.tool_input or ""
                if verbose:
                    print(f"[step {step}] ACT   : {tool_name}({tool_input!r})")

                observation = self._run_tool(tool_name, tool_input)

                # --- OBSERVE : record the result for the next THINK --------
                if verbose:
                    print(f"[step {step}] OBSERVE: {observation}")
                scratchpad.append(f"Action: {tool_name}({tool_input})")
                scratchpad.append(f"Observation: {observation}")
                continue

            # An unknown decision kind should never happen — fail loudly.
            raise AgentError(f"unknown decision kind: {decision.kind!r}")

        # ----- The loop hit its safety limit without finishing -------------
        message = f"Stopped after the {self.max_steps}-step safety limit."
        if verbose:
            print(f"\n[!] {message}")
        self.history.append({"role": "assistant", "content": message})
        return message

    def _run_tool(self, name: str, argument: str) -> str:
        """Look up and run a tool, turning any failure into a safe observation."""
        # The tool registry is a dict, so lookup is a simple membership test.
        if name not in self.tools:
            return f"ERROR: no tool named {name!r}"
        try:
            return self.tools[name].run(argument)
        except AgentError as error:
            # A tool failure must NOT crash the agent — report it and loop on.
            return f"ERROR: {error}"
        except Exception as error:                       # catch-all safety net
            return f"ERROR: unexpected {type(error).__name__}: {error}"


# ===========================================================================
# PART 7 — RUN SOME EXAMPLE TASKS  (section 06: the __main__ guard)
# ===========================================================================
def main() -> None:
    print("=" * 68)
    print("MINI AGENT — a from-scratch agent using every prerequisite")
    print("=" * 68)
    print("The 'LLM' here is a rule-based mock so this runs offline, free.")
    print("In the book, MockLLM.decide() becomes a real OpenAI API call.")

    # Assemble the agent: brain + tools.
    agent = Agent(llm=MockLLM(), tools=build_tool_registry())

    print(f"\nAgent ready with {len(agent.tools)} tools:")
    for tool in agent.tools.values():
        print(f"  - {tool.name:<12} {tool.description}")

    # A list of tasks; each exercises a different tool / path.
    tasks = [
        "What is 12 * 8 + 4?",
        "Please reverse the text: build an ai agent",
        "Count the words in: the agent loop has three phases",
        "Uppercase this: prerequisites complete",
        "Tell me a joke",                       # no tool matches -> direct answer
        "Calculate 100 / 0",                    # triggers a handled tool error
    ]

    for task in tasks:
        final_answer = agent.run(task)
        print(f"\n>>> FINAL ANSWER: {final_answer}")

    # The agent kept a running history across every task (section 01: lists).
    print(f"\n{'=' * 68}")
    print(f"Conversation history holds {len(agent.history)} messages "
          f"({len(tasks)} tasks x user+assistant).")
    print("=" * 68)
    print("""
You have now seen, in one program:
  * dicts & lists      - messages, history, the tool registry
  * a while loop       - the think/act/observe cycle, with a safety counter
  * functions          - every tool; type hints everywhere
  * classes/dataclasses- Tool, MockLLM, Agent, Decision
  * exceptions         - AgentError; tools fail safely without crashing
  * modules            - ast/operator from the standard library

Swap MockLLM for a real LLM call and this becomes a genuine AI agent.
That is exactly the journey 'Build an AI Agent (From Scratch)' takes you on.
Happy building!
""")


if __name__ == "__main__":
    main()
