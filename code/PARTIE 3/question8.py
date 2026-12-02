import csv

import matplotlib.pyplot as plt

from charger_instance import RACINE
from ecrire_csv import CHEMIN_CSV

# Le README cherche l'image dans le dossier principal
IMAGE = RACINE / "courbe_temperature.png"

# 1. Additionner les succès et les tentatives de chaque réglage
totaux = {}
with open(CHEMIN_CSV, encoding="utf-8") as fichier:
    for ligne in csv.DictReader(fichier):
        cle = (ligne["reglage"], ligne["T"])
        if cle not in totaux:
            totaux[cle] = [0, 0]
        totaux[cle][0] += int(ligne["succes"])
        totaux[cle][1] += int(ligne["tentatives"])

# 2. Calculer les taux en pourcentage
points = []
for (reglage, T), (succes, tentatives) in totaux.items():
    pourcentage = 100 * succes / tentatives
    print(reglage, T, succes, "/", tentatives, "=", round(pourcentage, 1), "%")
    if reglage == "uniforme":
        uniforme = pourcentage
    elif reglage == "glouton":
        glouton = pourcentage
    else:
        points.append((float(T), pourcentage))

points.sort()
temperatures = [T for T, _ in points]
taux = [p for _, p in points]

# 3. Tracer la courbe
plt.figure(figsize=(8, 5))
plt.plot(temperatures, taux, marker="o", label="Softmax (densités normalisées)")
plt.axhline(uniforme, linestyle="--", color="gray", label="Uniforme")
plt.axhline(glouton, linestyle=":", color="red", label="Glouton (T = 0)")
plt.xscale("log")
plt.xlabel("Température T (échelle log)")
plt.ylabel("Taux de succès (%)")
plt.title("compromis_10 : taux de succès selon T (3 graines × 300 tentatives)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(IMAGE, dpi=150)
print("Courbe enregistrée :", IMAGE)
plt.show()