"""
03_while_loops.py — Repeating work until a condition changes.

RUN IT:
    python3 02_control_flow/03_while_loops.py

WHY while LOOPS MATTER FOR AGENTS
---------------------------------
A `for` loop runs a KNOWN number of times. A `while` loop runs an UNKNOWN number
of times — it keeps going until some condition becomes False. An agent does not
know in advance how many reasoning steps it needs, so its main loop is a `while`.

WHAT YOU WILL LEARN
-------------------
* The structure of a while loop.
* Avoiding the dreaded infinite loop.
* break and continue inside while.
* A safety counter pattern (max iterations).
* A realistic sketch of an agent's main loop.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def main() -> None:
    # =======================================================================
    # 1. A BASIC while LOOP
    # =======================================================================
    # The block repeats AS LONG AS the condition is True.
    # Something inside the loop MUST eventually make the condition False,
    # otherwise the loop never ends.
    section("Basic while loop")

    countdown = 5
    while countdown > 0:
        print(f"  T-minus {countdown}")
        countdown -= 1          # <-- this line is what eventually ends the loop
    print("  Lift off!")

    # =======================================================================
    # 2. THE INFINITE LOOP — AND HOW TO AVOID IT
    # =======================================================================
    # If the condition never becomes False, the loop runs forever and your
    # program hangs. Always ask: "what makes this loop stop?"
    section("Avoiding infinite loops")
    print("  RULE: every while loop must change something that affects its")
    print("  condition, OR contain a `break`. Otherwise it runs forever.")

    # =======================================================================
    # 3. while WITH break — "loop forever, exit on a condition"
    # =======================================================================
    # `while True:` deliberately never ends on its own; a `break` exits it.
    # This is extremely common for agent loops and input loops.
    section("while True + break")

    attempts = 0
    while True:
        attempts += 1
        print(f"  trying to connect... (attempt {attempts})")
        # Pretend the connection succeeds on the 3rd try.
        connected = attempts >= 3
        if connected:
            print("  connected!")
            break               # leave the loop

    # =======================================================================
    # 4. while WITH continue
    # =======================================================================
    section("while + continue")

    number = 0
    while number < 10:
        number += 1
        if number % 2 == 0:
            continue            # skip the print for even numbers
        print(f"  odd: {number}")

    # =======================================================================
    # 5. THE SAFETY-COUNTER PATTERN  (very important for agents!)
    # =======================================================================
    # When a loop's end depends on something unreliable (an LLM deciding it is
    # "done"), ALWAYS add a maximum-iteration guard so a buggy run cannot loop
    # forever and burn money on API calls.
    section("Safety counter pattern")

    max_steps = 10
    step = 0
    task_done = False

    while not task_done and step < max_steps:
        step += 1
        print(f"  working... step {step}")
        # Pretend the task finishes on step 4.
        if step == 4:
            task_done = True

    if task_done:
        print(f"  task completed in {step} steps")
    else:
        print(f"  stopped after hitting the {max_steps}-step safety limit")

    # =======================================================================
    # 6. A REALISTIC AGENT LOOP SKETCH
    # =======================================================================
    # This is the SHAPE of every agent in the book. Real versions call an LLM
    # where this one uses a hard-coded script of decisions.
    section("Agent loop sketch")

    # A fake "plan" the agent will follow, one decision per step.
    scripted_decisions = ["use_tool", "use_tool", "final_answer"]

    step = 0
    max_steps = 5
    final_answer = None

    while final_answer is None and step < max_steps:
        # In a real agent, this decision comes from the LLM.
        decision = scripted_decisions[step] if step < len(scripted_decisions) else "final_answer"
        step += 1

        if decision == "use_tool":
            print(f"  step {step}: agent calls a tool, observes the result")
        elif decision == "final_answer":
            final_answer = "Here is the answer the agent produced."
            print(f"  step {step}: agent produces its final answer")

    print(f"\n  Loop ended after {step} step(s).")
    print(f"  Final answer: {final_answer}")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # balance = 100
    # day = 0
    # while balance > 0:
    #     day += 1
    #     balance -= 30          # spend 30 per day
    # print(f"Ran out of money on day {day}")


if __name__ == "__main__":
    main()
    your_turn()
