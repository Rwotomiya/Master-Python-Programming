# Module 03 - Functions

## Who is this for?

You can already write conditionals and loops (Module 02). Now you learn to
wrap logic into reusable, testable building blocks - the single biggest
jump in code quality a beginner can make.

## Prerequisites

- Modules 01 and 02.

## Learning objectives

1. Define functions with `def`, parameters, and a docstring.
2. Return values (and know why returning beats printing).
3. Use default arguments and call with keyword arguments.
4. Understand local vs global scope.
5. Recognise the two classic function bugs: forgetting `return`, and
   mutable default arguments.
6. Compose small functions into a bigger program (the mini-project).

## Key concepts in plain language

**Function** - a named block of code you can run whenever you like.
`def` *defines* it once; a *call* like `average([80, 90])` runs it.

**Parameter vs argument** - the variable in the definition (`def greet(name):`)
is the *parameter*; the value you pass in a call (`greet("Amina")`) is the
*argument*. In casual speech people mix them up - that is fine, but now you
know the difference.

**Return** - hands a result back to whoever called the function. A function
without `return` gives back `None`. `print` only shows text on the screen;
it does not hand anything back. That distinction is why we write functions
that *return* and do the printing at the end of the program.

**Default arguments** - parameters with a built-in value:
`def greet(name, greeting="Hello")`. Callers can override it.

**Keyword arguments** - calling with names, `greet(greeting="Habari", name="Ocen")`,
which makes calls self-documenting and order-independent.

**Scope** - names created inside a function exist only inside it. If you need
a value outside, `return` it; do not reach for `global`.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/03-functions`.
4. Build the mini-project: a class grade analyzer.

## Glossary

- **Docstring**: the `"""explanation"""` on the first line of a function. It is
  what `help(function_name)` shows.
- **Signature**: the function's name and parameters, e.g. `area(width, height)`.
- **Call stack / frame**: Python's bookkeeping for "which function is running".
  You only need the word when reading error tracebacks.
- **Refactor**: reorganising code without changing what it does. The mini-project
  asks you to refactor loops into functions.

## Common mistakes

1. `def double(x): print(x * 2)` - prints but returns `None`. Return instead.
2. `def add_item(item, basket=[])` - the mutable default trap (lesson section 6).
3. Calling a function and ignoring its result: `name.strip()` does nothing
   unless you assign it: `name = name.strip()`.
4. Editing a parameter and expecting the caller's variable to change (for
   immutable types like ints and strings, it will not).
