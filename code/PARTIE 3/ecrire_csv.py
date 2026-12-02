import csv

from charger_instance import RACINE

CHEMIN_CSV = RACINE / "mesures_compromis" / "mesures_compromis10.csv"


def ecrire_csv(lignes):
    """Enregistre une ligne par réglage et par graine."""
    CHEMIN_CSV.parent.mkdir(exist_ok=True)

    with open(CHEMIN_CSV, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.writer(fichier)
        writer.writerow(["reglage", "T", "graine", "tentatives", "succes", "taux"])
        writer.writerows(lignes)
        