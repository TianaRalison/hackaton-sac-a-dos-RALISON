from functionTentative import tentative

def solveur_budget(objets, K, V, budget, rng):
    """Enchaîne les tentatives, s'arrête au premier témoin.
    Retourne (réponse, témoin, nombre de tentatives utilisées)."""
    for essai in range(1, budget + 1):
        t = tentative(objets, K, V, rng)
        if t is not None:
            return "OUI", t, essai
    return "INCONNU", None, budget