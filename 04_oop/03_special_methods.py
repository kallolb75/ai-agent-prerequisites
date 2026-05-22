"""
03_special_methods.py — "Dunder" methods that hook into Python's syntax.

RUN IT:
    python3 04_oop/03_special_methods.py

WHAT ARE DUNDER METHODS?
------------------------
"Dunder" = Double UNDERscore, e.g. __init__. These are special method names
Python looks for to make your objects work with built-in syntax:
  * print(obj)     -> __str__
  * repr(obj)      -> __repr__
  * obj1 == obj2   -> __eq__
  * len(obj)       -> __len__
  * obj[key]       -> __getitem__
  * for x in obj   -> __iter__
  * with obj:      -> __enter__ / __exit__

You already met __init__. This file covers the rest you will actually use.
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


# ===========================================================================
# 1. __str__ AND __repr__ — how an object turns into text
# ===========================================================================
# __str__  : friendly text for END USERS (used by print()).
# __repr__ : unambiguous text for DEVELOPERS (used in the REPL, debuggers,
#            and when the object appears inside a list).
# If you only define one, define __repr__ — Python falls back to it.
class Message:
    """A single chat message in a conversation."""

    def __init__(self, role, content):
        self.role = role
        self.content = content

    def __str__(self):
        # What a user sees: print(message)
        return f"{self.role}: {self.content}"

    def __repr__(self):
        # What a developer sees: looks like the code that would recreate it.
        return f"Message(role={self.role!r}, content={self.content!r})"


# ===========================================================================
# 2. __eq__ — defining what "equal" means
# ===========================================================================
# By default, two objects are equal only if they are the SAME object.
# __eq__ lets you compare by VALUE instead.
class Coordinate:
    """An (x, y) point."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Coordinate({self.x}, {self.y})"

    def __eq__(self, other):
        # Only equal if `other` is also a Coordinate with the same x and y.
        if not isinstance(other, Coordinate):
            return NotImplemented
        return self.x == other.x and self.y == other.y


# ===========================================================================
# 3. __len__, __getitem__, __iter__, __contains__ — act like a container
# ===========================================================================
# Implementing these makes your object behave like a built-in list/dict, so
# len(), indexing, `for` loops, and `in` all "just work".
class Conversation:
    """A container for chat messages that behaves like a sequence."""

    def __init__(self):
        self._messages = []          # the leading _ hints "internal use"

    def add(self, role, content):
        self._messages.append(Message(role, content))

    def __len__(self):
        # Enables: len(conversation)
        return len(self._messages)

    def __getitem__(self, index):
        # Enables: conversation[0]  and slicing  conversation[1:]
        return self._messages[index]

    def __iter__(self):
        # Enables: for message in conversation
        return iter(self._messages)

    def __contains__(self, role):
        # Enables: "user" in conversation
        return any(m.role == role for m in self._messages)

    def __repr__(self):
        return f"Conversation({len(self)} messages)"


# ===========================================================================
# 4. __enter__ / __exit__ — work with the `with` statement
# ===========================================================================
# A class with these two methods is a "context manager": setup runs on enter,
# cleanup runs on exit (even if an error occurs). You will meet `with` again
# in section 07 when opening network connections / files.
class Timer:
    """Times the code inside a `with Timer():` block."""

    def __enter__(self):
        import time
        self._start = time.perf_counter()
        return self                  # the value bound by `as`

    def __exit__(self, exc_type, exc_value, traceback):
        import time
        elapsed = (time.perf_counter() - self._start) * 1000
        print(f"  [Timer] block took {elapsed:.1f} ms")
        # Returning False (or None) lets any exception propagate normally.
        return False


def main() -> None:
    # =======================================================================
    section("__str__ vs __repr__")
    msg = Message("user", "Hello, agent!")
    print("  print(msg)        ->", msg)          # uses __str__
    print("  repr(msg)         ->", repr(msg))    # uses __repr__
    # Inside a list, Python uses __repr__ for each element:
    print("  [msg]             ->", [msg])

    # =======================================================================
    section("__eq__ — comparing by value")
    a = Coordinate(1, 2)
    b = Coordinate(1, 2)
    c = Coordinate(9, 9)
    print("  a == b ?", a == b, "(same x,y -> equal by value)")
    print("  a == c ?", a == c)
    print("  a is b ?", a is b, "(still different objects in memory)")

    # =======================================================================
    section("Container dunders — len, index, iterate, in")
    convo = Conversation()
    convo.add("system", "You are helpful.")
    convo.add("user", "Hi!")
    convo.add("assistant", "Hello! How can I help?")

    print("  len(convo)          ->", len(convo))          # __len__
    print("  convo[0]            ->", convo[0])            # __getitem__
    print("  convo[-1]           ->", convo[-1])           # __getitem__
    print("  'user' in convo     ->", "user" in convo)     # __contains__
    print("  'tool' in convo     ->", "tool" in convo)
    print("  iterating with a for loop:")                  # __iter__
    for message in convo:
        print("    -", message)
    print("  repr(convo)         ->", repr(convo))

    # =======================================================================
    section("Context manager — __enter__ / __exit__")
    with Timer():
        # Pretend to do some work inside the timed block.
        total = sum(range(1_000_000))
    print("  (the Timer reported the duration automatically)")


# ---------------------------------------------------------------------------
# YOUR TURN — uncomment, predict the output, then run.
# ---------------------------------------------------------------------------
def your_turn() -> None:
    pass
    # class Money:
    #     def __init__(self, amount):
    #         self.amount = amount
    #     def __str__(self):
    #         return f"${self.amount:.2f}"
    # print(Money(7.5))


if __name__ == "__main__":
    main()
    your_turn()
