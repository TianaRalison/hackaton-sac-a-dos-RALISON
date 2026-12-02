import random

import chemins  # doit être avant les imports des Parties 1 et 2

from charger_instance import charger_instance
from scores_compromis import scores_densite
from functionTentative2 import tentative2


def mesurer(objets, K, V, scores, T, graine, budget=300):
    """Fait 'budget' tentatives et renvoie le nombre de succès."""
    rng = random.Random(graine)
    succes = 0

    for _ in range(budget):
        temoin = tentative2(objets, K, V, rng, scores, T)
        if temoin is not None:
            succes += 1

    return succes


if __name__ == "__main__":
    instance = charger_instance("compromis_10")
    objets = instance["objets"]
    K = instance["capacite"]
    V = instance["cible"]
    scores = scores_densite(objets)

    for graine in [101, 202, 303]:
        uniforme = mesurer(objets, K, V, None, 0, graine)
        glouton = mesurer(objets, K, V, scores, 0, graine)
        print("graine", graine, "| uniforme :", uniforme, "| glouton :", glouton)