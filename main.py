
import sys
import runpy
from pathlib import Path


# Chemin principal du projet
BASE_DIR = Path(__file__).resolve().parent

# Dossiers des deux parties
PARTIE1_DIR = BASE_DIR / "code" / "PARTIE 1"
PARTIE2_DIR = PARTIE1_DIR / "PARTIE 2"

# Ajouter les dossiers pour les imports
sys.path.insert(0, str(PARTIE1_DIR))
sys.path.insert(0, str(PARTIE2_DIR))


# Instances utilisees dans le projet
cours_3 = {
    "objets": [(4, 7), (3, 5), (3, 5)],
    "K": 6,
    "V": 10
}

impossible_3 = {
    "objets": [(4, 7), (3, 5), (3, 5)],
    "K": 6,
    "V": 11
}

qualite_6 = {
    "objets": [(9, 19), (2, 5), (2, 5),
               (2, 5), (2, 5), (2, 5)],
    "K": 10,
    "V": 25
}


def afficher_menu():
    print("\n====================================")
    print("          PROJET SAC A DOS")
    print("====================================")

    print("\nPARTIE 1 - TIRAGE UNIFORME")
    print("1. Mesurer le taux de succes sur cours_3")
    print("2. Tester le solveur sur impossible_3")

    print("\nPARTIE 2 - SCORES ET TIRAGES")
    print("3. Verifier le tirage pondere sur cours_3")
    print("4. Mesurer les politiques sur qualite_6")

    print("\n5. Executer toutes les experiences")
    print("0. Quitter")

    print("====================================")


def afficher_instance(nom, instance):
    print("\n====================================")
    print("INSTANCE :", nom)
    print("====================================")

    for i, (poids, valeur) in enumerate(instance["objets"]):
        print(
            f"Objet {i} : poids = {poids}, "
            f"valeur = {valeur}"
        )

    print("\nCapacite K =", instance["K"])
    print("Valeur cible V =", instance["V"])

    print("====================================")


def executer(fichier, dossier):
    chemin = dossier / fichier

    print("\nExecution de", fichier)
    print("------------------------------------")

    print("Chemin recherche :", chemin)
    print("Fichier existe :", chemin.is_file())

    runpy.run_path(str(chemin), run_name="__main__")


def main():

    while True:
        afficher_menu()

        choix = input("Votre choix : ")

        if choix == "1":
            afficher_instance("cours_3", cours_3)
            executer("tauxDeSucces.py", PARTIE1_DIR)

        elif choix == "2":
            afficher_instance("impossible_3", impossible_3)
            executer("impossible_3.py", PARTIE1_DIR)

        elif choix == "3":
            afficher_instance("cours_3", cours_3)
            print("Temperature T = 0.10")
            executer("testTiragePondere.py", PARTIE2_DIR)

        elif choix == "4":
            afficher_instance("qualite_6", qualite_6)
            executer("mesuresQualite6.py", PARTIE2_DIR)

        elif choix == "5":
            afficher_instance("cours_3", cours_3)
            executer("tauxDeSucces.py", PARTIE1_DIR)

            afficher_instance("impossible_3", impossible_3)
            executer("impossible_3.py", PARTIE1_DIR)

            afficher_instance("cours_3", cours_3)
            print("Temperature T = 0.10")
            executer("testTiragePondere.py", PARTIE2_DIR)

            afficher_instance("qualite_6", qualite_6)
            executer("mesuresQualite6.py", PARTIE2_DIR)

        elif choix == "0":
            print("\nFin du programme.")
            break

        else:
            print("\nChoix invalide. Veuillez recommencer.")


if __name__ == "__main__":
    main()
