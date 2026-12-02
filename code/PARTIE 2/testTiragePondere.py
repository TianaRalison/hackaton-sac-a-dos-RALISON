
import random
from collections import Counter

from functionChoisir2 import choisir

# Objets de cours_3 : A, B et C
objets = [
    (4, 7),
    (3, 5),
    (3, 5)
]

# Calcul des densites brutes
scores = [
    valeur / poids
    for poids, valeur in objets
]

# Liste fixe des candidats
candidats = [0, 1, 2]

# Parametres du tirage
T = 0.10
nombre_tirages = 100000

# Generateur aleatoire avec une graine fixe
rng = random.Random(101)

# Effectuer les 100 000 tirages
resultats = []

for _ in range(nombre_tirages):
    choix = choisir(rng, candidats, scores, T)
    resultats.append(choix)

# Compter les tirages de chaque objet
compteurs = Counter(resultats)

# Afficher les frequences observees
noms = ["A", "B", "C"]

print("Verification du tirage pondere")
print("--------------------------------")

for i in range(3):
    nombre = compteurs[i]
    frequence = nombre / nombre_tirages

    print(
        f"Objet {noms[i]} : "
        f"{nombre} tirages, "
        f"frequence = {frequence:.4f}"
    )
