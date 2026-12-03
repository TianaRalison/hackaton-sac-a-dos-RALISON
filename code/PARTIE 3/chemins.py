import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]

sys.path.append(str(CODE / "PARTIE 1"))
sys.path.append(str(CODE / "PARTIE 1" / "PARTIE 2"))