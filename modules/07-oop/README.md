# Module 07 - Object-Oriented Programming

## Who is this for?

You have built functions over dicts (Modules 03-06) and you have already
*used* objects constantly - `"text".upper()`, lists, dicts are all objects.
Now you define your own.

## Prerequisites

- Modules 01-06, especially dicts and exceptions.

## Learning objectives

1. Define a class with `__init__`, attributes, and methods.
2. Explain `self` without hand-waving.
3. Use `__str__` (and meet `__repr__`).
4. Write class invariants and enforce them by raising exceptions.
5. Use inheritance where it clarifies, and know when composition is better.
6. Compare "dict + functions" with "class" and choose appropriately.

## Key concepts in plain language

**Class** - a blueprint bundling data (attributes) and behaviour (methods).
**Instance / object** - one concrete thing built from the blueprint.

**`self`** - the instance the method was called on. `wallet.deposit(500)`
is Python's way of writing `Wallet.deposit(wallet, 500)`. That is the whole
mystery: `self` is the object itself, passed automatically.

**`__init__`** - the setup method that runs when you create an instance.
Set every attribute here so instances are complete from birth.

**`__str__`** - what `print(obj)` shows. `__repr__` is the developer view -
unambiguous, ideally something that could rebuild the object.

**Invariant** - a rule that must always hold ("balance is never negative").
Enforce it inside the methods, so outside code cannot break it.

**Inheritance** - `class SavingsWallet(Wallet)` gets everything Wallet has
and can extend or override it. Use it for "is-a" relationships; when in
doubt, plain composition (an object holding another object) is simpler.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/07-oop`.
4. Build the mini-project: an inventory system (the original README's task).

## Glossary

- **Attribute**: a variable that belongs to an object: `wallet.owner`.
- **Method**: a function that belongs to an object: `wallet.deposit(500)`.
- **Constructor**: informally, `__init__` - the method that builds a new instance.
- **Override**: a subclass replacing an inherited method with its own version.
- **Encapsulation**: keeping data and the rules that protect it together,
  so the rest of the program goes through methods instead of poking fields.

## Common mistakes

1. Forgetting `self` in a method definition, or forgetting `self.` when
   accessing an attribute (`return owner` instead of `return self.owner`).
2. Mutable class attributes shared by every instance:
   `class T: items = []` - every instance appends to the SAME list. Set
   mutable attributes in `__init__`.
3. Writing `__init__` like a function call (`Wallet.__init__()`) - create
   instances by calling the class: `Wallet("Amina")`.
4. Deep inheritance trees (Animal -> Dog -> Puppy -> ...). Two levels is
   usually enough; prefer composition.
5. `__str__` printing instead of returning a string - it must RETURN.
