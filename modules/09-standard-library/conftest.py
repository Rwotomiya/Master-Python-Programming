"""Let tests import this module's files when pytest runs from anywhere.

Modules across the repo share file basenames (every module has an
exercises.py), so before putting this folder on sys.path we evict any
previously imported module of the same name - otherwise a full-repo
pytest run would reuse the first module's code for every later module.
"""

import sys
from pathlib import Path

for name in ("exercises", "mini_project", "mini_project_solution", "shopcalc", "starter"):
    sys.modules.pop(name, None)
sys.path.insert(0, str(Path(__file__).parent))
