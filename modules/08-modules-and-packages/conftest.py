"""Make `import exercises` and `import shopcalc` work from anywhere."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
