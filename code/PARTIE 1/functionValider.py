def valider(objets, K, V, indices):
    """objets : liste de (poids, valeur). indices : objets tels que x_i = 1."""
    n = len(objets)
    if any(not isinstance(i, int) or i < 0 or i >= n for i in indices):
        return False                                   # indice invalide
    if len(set(indices)) != len(indices):
        return False                                   # doublon
    if sum(objets[i][0] for i in indices) > K:
        return False                                   # poids > K
    return sum(objets[i][1] for i in indices) >= V     # valeur >= V