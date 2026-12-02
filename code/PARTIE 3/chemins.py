import sys
from pathlib import Path

# Le dossier "code" est juste au-dessus de "PARTIE 3"
CODE = Path(__file__).resolve().parents[1]

# On ajoute les dossiers des Parties 1 et 2 à la liste de recherche de Python
sys.path.append(str(CODE / "PARTIE 1"))
sys.path.append(str(CODE / "PARTIE 1" / "PARTIE 2"))