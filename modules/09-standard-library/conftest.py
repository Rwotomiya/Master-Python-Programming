"""Let tests import exercises/lesson from this module's folder."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
