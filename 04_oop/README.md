# 04 — Object-Oriented Programming (OOP)

> **Book prerequisite:** *"Basic object-oriented programming (OOP) concepts, such
> as classes."*

A **class** is a blueprint. An **object** (or "instance") is a thing built from
that blueprint. OOP lets you bundle related **data** and **behaviour** together.

In this book you will build an `Agent` class, a `Tool` class, a `Memory` class —
so this section is essential.

## Files, in order

| # | File | What you learn |
| - | ---- | -------------- |
| 1 | `01_classes_and_objects.py` | `class`, `__init__`, instance attributes, methods, `self` |
| 2 | `02_inheritance.py` | Subclasses, `super()`, overriding, polymorphism |
| 3 | `03_special_methods.py` | "Dunder" methods: `__str__`, `__repr__`, `__eq__`, `__len__` |
| 4 | `04_properties.py` | Computed attributes and validation with `@property` |
| 5 | `05_dataclasses.py` | `@dataclass` — classes for holding data with far less code |

## How to run

```bash
python3 04_oop/01_classes_and_objects.py
python3 04_oop/02_inheritance.py
python3 04_oop/03_special_methods.py
python3 04_oop/04_properties.py
python3 04_oop/05_dataclasses.py
```

## The vocabulary

| Term | Meaning |
| ---- | ------- |
| **class** | The blueprint (`class Agent:`) |
| **instance / object** | A specific thing built from the class (`my_agent = Agent()`) |
| **attribute** | A piece of data stored on an object (`my_agent.name`) |
| **method** | A function defined inside a class (`my_agent.run()`) |
| **`__init__`** | The "constructor" — sets up a new instance |
| **`self`** | Inside a method, refers to the instance the method was called on |

## Why this matters for AI agents

```python
agent = Agent(name="Researcher", tools=[search_tool, calc_tool])
agent.run("What is the population of France?")
```

Everything about an agent — its tools, its memory, its model settings — lives
together inside an object. This section teaches you to design that object.
