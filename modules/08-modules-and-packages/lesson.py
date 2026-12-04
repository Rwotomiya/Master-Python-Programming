"""Module 08 lesson: modules, packages, imports, and __name__.

Run with:  python lesson.py   (from this folder)
"""
import math                       # style 1: import the whole module
from math import floor            # style 2: import one famous name
from pathlib import Path          # style 2 again

# Style 3 - import from YOUR OWN package that lives in this folder:
from shopcalc import discounts, prices           # import submodules...
from shopcalc import with_vat                    # ...or the re-exported name

# ---------------------------------------------------------------------------
# 1. Standard library modules - tools that ship with Python
# ---------------------------------------------------------------------------
# Python's batteries included: math, random, csv, json, datetime, pathlib,
# collections, statistics... hundreds of tested tools, zero installs.

print(math.sqrt(144))         # 12.0
print(math.pi)                # 3.141592653589793
print(Path(__file__).name)    # lesson.py - this very file's name

# ---------------------------------------------------------------------------
# 2. Importing your own code
# ---------------------------------------------------------------------------
# shopcalc/prices.py defines with_vat, total, affordable. Because the
# package folder sits next to this file, Python finds it on the search path.

basket = [2500, 3800, 1500]
print(f"Subtotal: {prices.total(basket):,}")
print(f"With VAT: {prices.with_vat(prices.total(basket)):,.0f}")
print(f"Affordable under 3000: {prices.affordable(basket, 3000)}")

# The three import styles, same function:
print(math.floor(prices.with_vat(1000)))   # style 1: origin always visible
print(floor(prices.with_vat(1000)))        # style 2: shorter, but the
                                           # reader may ask "floor from where?"
print(discounts.discount_for(12))          # style 3: module shows origin

# WHY STYLE 3 IS OFTEN BEST: `prices.total(...)` tells the reader exactly
# which file the function came from. Bare `total(...)` could be anyone's.

# ---------------------------------------------------------------------------
# 3. __name__ - the dual-life of a module
# ---------------------------------------------------------------------------

def shout(text: str) -> str:
    """Uppercase a text (a tiny function worth reusing across files)."""
    return text.upper() + "!"


# Every module has a __name__. When RUN directly it is "__main__":
print(f"This file's __name__ is {__name__!r}")

# When IMPORTED it is the module's path ("shopcalc.prices", say). That
# difference powers the standard guard - put demo code under it so
# importers do not get surprise output:

if __name__ == "__main__":
    # Only runs via `python lesson.py`, never via `import lesson`.
    print(shout("modules are easy"))

# Look at shopcalc/prices.py: no demo code, no print - importing it is
# silent. That is the discipline: modules hold definitions; scripts under
# if __name__ == "__main__": hold behaviour.

# ---------------------------------------------------------------------------
# 4. Anatomy of the shopcalc package
# ---------------------------------------------------------------------------
#   shopcalc/
#   |-- __init__.py      <- marks the folder as a package; re-exports names
#   |-- prices.py        <- price helpers
#   +-- discounts.py     <- discount rules
#
# One job per file. When the discount rules change, you open discounts.py,
# not a 900-line everything.py. Small files are the reason imports exist.

print(f"Package re-export works: {with_vat(1000):,.0f} includes VAT")

# ---------------------------------------------------------------------------
# 5. Third-party packages: venv + pip (no internet needed to read this)
# ---------------------------------------------------------------------------
# The workflow, from any project folder:
#
#   python -m venv .venv            # 1. create a private sandbox
#   .venv\Scripts\activate          # 2. enter it (Windows)
#   source .venv/bin/activate       #    (macOS/Linux)
#   pip install requests            # 3. install what you need
#   pip freeze > requirements.txt   # 4. record exact versions
#   pip install -r requirements.txt #    (teammates recreate your setup)
#
# This repository's requirements.txt pins pytest the same way.
#
# COMMON MISTAKE: installing into the global Python. Two projects needing
# different versions of the same library is then unsolvable. Always venv.
#
# COMMON MISTAKE: naming a file math.py or random.py. Your file would
# SHADOW the standard library module for every import in that folder.
