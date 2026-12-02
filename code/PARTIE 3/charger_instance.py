import json
from pathlib import Path

# Dossier principal du projet (deux niveaux au-dessus de "PARTIE 3")
RACINE = Path(__file__).resolve().parents[2]


def charger_instance(nom):
    """Lit le fichier instances/<nom>.json et renvoie son contenu."""
    chemin = RACINE / "instances" / f"{nom}.json"
    with open(chemin, encoding="utf-8") as fichier:
        return json.load(fichier)


# Test : s'exécute seulement si on lance ce fichier directement
if __name__ == "__main__":
    instance = charger_instance("compromis_10")
    print("K =", instance["capacite"])
    print("V =", instance["cible"])
    for i, (poids, valeur) in enumerate(instance["objets"]):
        print(i, instance["noms"][i], "poids =", poids, "valeur =", valeur)