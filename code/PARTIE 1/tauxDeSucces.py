import random
from functionTentative import tentative
from solveur_budget import solveur_budget   

COURS_3 = [(4, 7), (3, 5), (3, 5)]   # A, B, C
K, V = 6, 10

total = 0
for graine in (101, 202, 303):
    rng = random.Random(graine)
    succes = sum(tentative(COURS_3, K, V, rng) is not None for _ in range(300))
    total += succes
    print(f"graine {graine} : {succes}/300 = {succes / 3:.1f} %")

print(f"total : {total}/900 = {total / 9:.1f} %")