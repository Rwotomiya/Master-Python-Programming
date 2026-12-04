# Module 08 - Modules and Packages

## Who is this for?

You have been writing one-file programs. Real projects split code across
many files. This module teaches how Python finds, shares, and organises
code - and you will finish the course able to read almost any open-source
project layout.

## Prerequisites

- Modules 01-07.

## Learning objectives

1. Import from the standard library and from your own files.
2. Know the three import styles and when each is clearest.
3. Explain `if __name__ == "__main__":` and use it everywhere.
4. Build a package: a folder with `__init__.py`.
5. Install third-party packages with pip into a virtual environment.
6. Keep modules small and focused (one job per file).

## Key concepts in plain language

**Module** - any `.py` file. `math` is a module; so is your `prices.py`.
**Package** - a folder of modules with an `__init__.py` file marking it as
one importable unit.

**The three import styles**

```python
import math                    # use as math.sqrt(2)
from math import sqrt          # use as sqrt(2) - fine for famous names
from shopcalc import prices    # use as prices.with_vat(...) - explicit
```

Prefer the first and third in bigger projects: the name always shows where
a function came from, which matters once a project spans many files.

**`if __name__ == "__main__":`** - code below this line runs only when the
file is executed directly (`python prices.py`), not when it is imported.
It is how a file can be both a reusable module AND a runnable script.

**Virtual environment** - a private sandbox of installed packages per
project, created with `python -m venv .venv`. It stops one project's
libraries from breaking another's.

**pip** - the installer: `pip install requests`. `pip list` shows what you
have; `pip freeze > requirements.txt` records it for teammates.

## What is in this module

- `shopcalc/` - a small package built during the lesson (prices, discounts).
- `lesson.py` - imports and uses it; explains every line.
- `exercises.py` + `tests/` + `solutions/` - as in every module.

## Glossary

- **Namespace**: where a name lives. `math.pi` and your own `pi` are
  different names precisely because one lives in the `math` namespace.
- **`__init__.py`**: the file that marks a folder as a package; it can also
  re-export the package's main pieces.
- **Search path**: the ordered list of places Python looks for modules -
  the script's folder first, then installed packages.
- **Dependency**: another package your code needs to run.
- **PEP 8 naming**: modules use short all-lowercase names (`shopcalc`, not
  `ShopCalc` or `shop_calc_final_v2`).

## Common mistakes

1. Naming your file after a standard library module (`random.py`, `math.py`)
   - your file shadows the real one and imports break mysteriously.
2. Circular imports: file A imports B, B imports A. Restructure instead -
   move the shared code into a third module both can import.
3. `pip install` outside a virtual environment - global clutter and
   version conflicts.
4. Putting everything in `__init__.py` - it should stay small.
5. Copy-pasting code between files instead of importing one shared copy.
