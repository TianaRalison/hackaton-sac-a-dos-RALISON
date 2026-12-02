import chemins  # doit être avant les imports des Parties 1 et 2

from charger_instance import charger_instance
from scores_compromis import scores_densite
from mesurer import mesurer
from ecrire_csv import ecrire_csv, CHEMIN_CSV

GRAINES = [101, 202, 303]
BUDGET = 300

instance = charger_instance("compromis_10")
objets = instance["objets"]
K = instance["capacite"]
V = instance["cible"]
scores = scores_densite(objets)

# Chaque réglage : (nom, scores à utiliser, température)
reglages = [
    ("uniforme", None, None),
    ("glouton", scores, 0),
    ("softmax", scores, 0.05),
    ("softmax", scores, 0.15),
    ("softmax", scores, 0.30),
    ("softmax", scores, 0.70),
    ("softmax", scores, 2),
]

lignes = []

for nom, s, T in reglages:
    for graine in GRAINES:
        temperature = 0 if T is None else T
        succes = mesurer(objets, K, V, s, temperature, graine, BUDGET)
        taux = succes / BUDGET
        colonne_T = "" if T is None else T
        lignes.append([nom, colonne_T, graine, BUDGET, succes, round(taux, 4)])
        print(nom, colonne_T, graine, succes)

ecrire_csv(lignes)
print("CSV enregistré :", CHEMIN_CSV)