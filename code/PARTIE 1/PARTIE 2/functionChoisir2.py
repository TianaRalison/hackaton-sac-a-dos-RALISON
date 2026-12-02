
import math

def choisir(rng, candidats, scores, T):
    """Choisit un candidat selon le glouton ou le softmax."""

    if not candidats:
        return None

    if T < 0:
        raise ValueError("La temperature doit etre positive ou nulle")

    # Un seul tirage aleatoire
    u = rng.random()

    # Cas 1 : tirage uniforme
    if scores is None:
        return candidats[int(u * len(candidats))]

    scores_candidats = [scores[i] for i in candidats]

    # Cas 2 : glouton T = 0
    if T == 0:
        meilleur_score = max(scores_candidats)

        meilleurs = [
            candidats[k]
            for k in range(len(candidats))
            if scores_candidats[k] == meilleur_score
        ]

        position = int(u * len(meilleurs))

        return meilleurs[position]

    # Cas 3 : softmax T > 0
    m = max(scores_candidats)

    poids = [
        math.exp((q - m) / T)
        for q in scores_candidats
    ]

    total = sum(poids)

    probabilites = [
        a / total
        for a in poids
    ]

    cumul = 0.0

    for k in range(len(candidats)):
        cumul += probabilites[k]

        if cumul > u:
            return candidats[k]

    # Protection contre les erreurs d'arrondi
    return candidats[-1]
