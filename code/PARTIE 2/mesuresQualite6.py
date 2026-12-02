
import random

from functionTentative2 import tentative2
from functionQualites import qualites
from functionNormaliser import normaliser


# Instance qualite_6
objets = [
    (9, 19),
    (2, 5),
    (2, 5),
    (2, 5),
    (2, 5),
    (2, 5)
]

K = 10
V = 25

# Parametres des experiences
graines = [101, 202, 303]
nombre_tentatives = 300


# Calcul et normalisation des scores par valeur
scores_valeur = qualites(objets, "valeur")
scores_valeur = normaliser(scores_valeur)

# Calcul et normalisation des scores par densite
scores_densite = qualites(objets, "densite")
scores_densite = normaliser(scores_densite)


# Definition des trois politiques
politiques = [
    ("Uniforme", None),
    ("Glouton par valeur", scores_valeur),
    ("Glouton par densite", scores_densite)
]


print("Mesures sur qualite_6")
print("----------------------")

for nom, scores in politiques:

    total_succes = 0
    total_tentatives = 0

    for graine in graines:

        rng = random.Random(graine)

        for _ in range(nombre_tentatives):

            temoin = tentative2(
                objets,
                K,
                V,
                rng,
                scores,
                T=0
            )

            if temoin is not None:
                total_succes += 1

            total_tentatives += 1

    taux = total_succes / total_tentatives * 100

    print(
        f"{nom} : {total_succes}/{total_tentatives} succes, "
        f"taux = {taux:.1f}%"
    )
