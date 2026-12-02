
from functionValider import valider
from functionChoisir2 import choisir


def tentative2(objets, K, V, rng, scores=None, T=0):
    """Retourne un temoin valide ou None selon la politique de choix."""

    # Initialiser le sac vide
    x = [0] * len(objets)
    poids = 0
    valeur = 0

    while True:

        # Verifier si la cible est atteinte
        if valeur >= V:
            temoin = [i for i, xi in enumerate(x) if xi]
            return temoin if valider(objets, K, V, temoin) else None

        # Rechercher les objets encore disponibles et admissibles
        candidats = [
            j for j in range(len(objets))
            if x[j] == 0 and poids + objets[j][0] <= K
        ]

        # Si aucun objet ne peut etre ajoute
        if not candidats:
            return None

        # Choisir un candidat selon les scores
        j = choisir(rng, candidats, scores, T)

        # Ajouter l'objet au sac
        x[j] = 1
        poids += objets[j][0]
        valeur += objets[j][1]
