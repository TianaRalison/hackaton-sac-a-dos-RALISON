from functionValider import valider
from functionChoisir import choisir

def tentative(objets, K, V, rng):
    """Une tentative uniforme. Retourne un témoin validé ou None."""
    n = len(objets)
    x = [0] * n                      # sac vide : x_i = 0 pour tout i
    poids = valeur = 0               # ∑ w_i x_i et ∑ v_i x_i

    while True:
        # 1. Tester la cible : ∑ v_i x_i >= V
        if valeur >= V:
            temoin = [i for i in range(n) if x[i] == 1]
            return temoin if valider(objets, K, V, temoin) else None

        # 2. Lister les objets inutilisés qui tiennent encore
        candidats = [j for j in range(n)
                     if x[j] == 0 and poids + objets[j][0] <= K]

        # 3. Liste épuisée : pas de témoin
        if not candidats:
            return None

        # 4. Tirer un seul objet et l'ajouter (x_j <- 1)
        j = choisir(rng, candidats)
        x[j] = 1
        poids += objets[j][0]
        valeur += objets[j][1]