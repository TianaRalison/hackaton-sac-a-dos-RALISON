import random
from solveur_budget import solveur_budget

COURS_3 = [(4, 7), (3, 5), (3, 5)]   # A, B, C

rng = random.Random(101)
print("impossible_3 :", solveur_budget(COURS_3, 6, 11, 300, rng))