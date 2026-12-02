import chemins  # doit être avant les imports des Parties 1 et 2

from charger_instance import charger_instance
from functionQualites import qualites
from functionNormaliser import normaliser


def scores_densite(objets):
    """Densités des objets, ramenées entre 0 et 1."""
    densites = qualites(objets, "densite")
    return normaliser(densites)


if __name__ == "__main__":
    instance = charger_instance("compromis_10")
    scores = scores_densite(instance["objets"])
    for nom, score in zip(instance["noms"], scores):
        print(nom, round(score, 4))