from functionValider import valider
from functionChoisir import choisir

def tentative(objets, K, V, rng):
    """Retourne un témoin validé (liste d'indices) ou None."""
    x = [0] * len(objets)                              # sac vide
    poids = valeur = 0
    while True:
        if valeur >= V:                                # cible atteinte
            temoin = [i for i, xi in enumerate(x) if xi]
            return temoin if valider(objets, K, V, temoin) else None
        candidats = [j for j in range(len(objets))
                     if x[j] == 0 and poids + objets[j][0] <= K]
        if not candidats:                              # liste épuisée
            return None
        j = choisir(rng, candidats)                    # un seul objet tiré
        x[j] = 1
        poids += objets[j][0]
        valeur += objets[j][1]