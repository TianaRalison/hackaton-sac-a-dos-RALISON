<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** Groupe RAHARIMALALA (3 étudiants) · **Mention et niveau :** M1 IGGLIA 4A

| Membre (NOM, prénom)                   | Compte GitHub                   |
| -------------------------------------- | ------------------------------- |
| ANDRIANARIMANJATO Njara                | https://github.com/AndrianNjara |
| RAHARIMALALA Henintsoa Tahiana Milenah | https://github.com/MilenahR     |
| RALISON Lanto Tiana Irene              | https://github.com/TianaRalison |

|                                                                                                                                                           |                                                            |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| **Dépôt**                                                                                                                                                 | https://github.com/TianaRalison/hackaton-sac-a-dos-RALISON |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui                                                        |
| **Date du dernier commit**                                                                                                                                | 03 Dec 2026                                                |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

|                                           |                                                                                                                                                                                                                                                                                                                                           |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Langage et version**                    | Python 3.15                                                                                                                                                                                                                                                                                                                               |
| **Bibliothèques utilisées** (et pourquoi) | `random` (générateur pseudo-aléatoire avec graine), `math` (`exp` du softmax), `json` (lecture des instances), `csv` (écriture des mesures), `matplotlib` (courbe de température), `pathlib` (chemins des fichiers), `sys` (gestion des chemins d'import), `collections.Counter` (comptage des fréquences dans le test du tirage pondéré) |
| **Générateur pseudo-aléatoire**           | `random.Random(graine)` de la bibliothèque standard : une instance indépendante par graine (101, 202, 303), créée au début de chaque série de tentatives. Un seul `rng.random()` par choix.                                                                                                                                               |
| **Graines**                               | 101, 202, 303                                                                                                                                                                                                                                                                                                                             |
| **Tentatives par graine et par réglage**  | 300 (soit 900 par réglage)                                                                                                                                                                                                                                                                                                                |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
python main.py
python "code/PARTIE 3/question7.py"
python "code/PARTIE 3/question8.py"

```

Organisation du dépôt (un mot par fichier ou dossier) :

```
code/
  PARTIE 1/ validation
    functionChoisir.py  = choix
    functionTentative.py = tentative
    functionValider.py = validation
    impossible_3.py = impossibilité
    Question3.py = question3
    solveur_budget.py = solveur
    tauxDeSucces.py = succès
  PARTIE 2/ = pondération
    functionChoisir2.py = tirage
    functionNormaliser.py = normalisation
    functionQualites.py = qualité
    functionTentative2.py = tentative
    mesuresQualite6.py = mesures
    testTiragePondere.py = test
  PARTIE 3/ = expériences
    charger_instance.py = chargement
    chemins.py = chemins
    ecrire_csv.py = écriture
    mesurer.py = mesure
    question7.py = question7
    question8.py = question8
    scores_compromis.py = scores
    instances/ = instances
    mesures_compromis/ = résultats
.gitignore = exclusions
courbe_temperature.png = courbe
main.py = lancement
README.md = compte-rendu

```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

| Colonne      | Sens                                                                                                                                                                              |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `reglage`    | Stratégie de sélection testée : `uniforme` (choix au hasard), `glouton` (toujours le meilleur choix estimé) ou `softmax` (choix probabiliste pondéré par la qualité).             |
| `T`          | Température du softmax. Plus elle est basse, plus on se rapproche du glouton ; plus elle est haute, plus on se rapproche de l'uniforme. Vide pour `uniforme`, `0` pour `glouton`. |
| `graine`     | Graine aléatoire (101, 202, 303) pour rendre l'essai reproductible. Trois graines par réglage permettent de mesurer la variabilité.                                               |
| `tentatives` | Nombre d'essais par exécution (ici 300).                                                                                                                                          |
| `succes`     | Nombre d'essais ayant donné un résultat réussi.                                                                                                                                   |
| `taux`       | Taux de réussite : `succes / tentatives`, arrondi à 4 décimales.                                                                                                                  |

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
| ---------- | -------- | -------------------- | ---------------------- | --------------------------------- |
| (1, 1, 0)  | {A, B}   | 4 + 3 = 7            | 7 + 5 = 12             | poids 7 > 6 REFUSER               |
| (1, 0, 0)  | {A}      | 4                    | 7                      | valeur 7 < 10 REFUSER             |
| (0, 1, 1)  | {B, C}   | 3 + 3 = 6            | 5 + 5 = 10             | 6 ≤ 6 et 10 ≥ 10 ACCEPTER         |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Au 1er tirage, A, B et C sont admissibles : 1/3 chacun.
Si A est tiré : le poids est 4, rien ne rentre ensuite (4 + 3 = 7 > 6), la valeur est 7 < 10 : échec.
Si B (ou C) est tiré : l'autre rentre (3 + 3 = 6) et la valeur vaut 10 : succès.
Donc P = 1/3 + 1/3 = 2/3.

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin :
    - Les objets sont une liste de couples `(poids, valeur)`. L'indice de l'objet est sa position dans la liste (0 à n−1), donc deux objets identiques gardent des indices distincts.
    - Une décision x est représentée par la liste des indices des objets pris (ceux où xᵢ = 1). Par exemple, x = (0, 1, 1) devient `[1, 2]`.
    - Un témoin est cette liste d'indices quand elle a été validée. En cas d'échec, on renvoie `None`.

- Ce que vérifie notre fonction de validation, dans quel ordre :
    1. Les indices existent (chaque indice est compris entre 0 et n−1).
    2. Il n'y a pas de doublon (un objet n'est pris qu'une seule fois).
    3. Le poids total est ≤ K.
    4. La valeur totale est ≥ V.

    Elle renvoie `True` seulement si les quatre conditions sont remplies. On vérifie les indices en premier, pour ne pas lire un objet qui n'existe pas lors du calcul des sommes.

- Comment notre tentative liste les candidats et s'arrête :
    - Elle part du sac vide (poids 0, valeur 0, aucun objet pris).
    - À chaque étape, elle teste d'abord la cible : si valeur ≥ V, elle s'arrête et renvoie le témoin (après validation).
    - Sinon, elle liste les candidats : les objets j non pris (xⱼ = 0) tels que `poids actuel + wⱼ ≤ K`.
    - Si la liste est vide, elle s'arrête et renvoie `None` (échec).
    - Sinon, elle tire un seul candidat avec `choisir` (un seul `rng.random()` par choix), l'ajoute au sac, met à jour le poids et la valeur, puis recommence.
    - Une nouvelle tentative repart toujours du sac vide.

### Premier contrôle

| Instance  | Graine | Tentatives | Succès | Taux  |
| --------- | ------ | ---------- | ------ | ----- |
| `cours_3` | 101    | 300        | 188    | 62,7% |
| `cours_3` | 202    | 300        | 206    | 68,7% |
| `cours_3` | 303    | 300        | 208    | 69,3% |
| **Total** |        | 900        | 602    | 66,9% |

Écart entre notre prédiction et notre mesure, et explication :

Notre prédiction était 2/3 ≈ **66,7 %**. Notre mesure est de 602 succès sur 900 tentatives, soit **66,9 %**. L'écart est d'environ 0,2 point : il est très faible.

Les taux par graine varient un peu (62,7 %, 68,7 % et 69,3 %). C'est normal : avec seulement 300 tirages par graine, le hasard fait fluctuer le résultat. En réunissant les trois graines (900 tentatives), la mesure se rapproche de la valeur théorique.

La mesure confirme donc notre raisonnement :

- si le 1er objet tiré est A (probabilité 1/3), le sac est bloqué et la tentative échoue ;
- si le 1er objet tiré est B ou C (probabilité 2/3), l'autre rentre ensuite et la tentative réussit.

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

Le solveur répète `tentative` jusqu'au premier témoin trouvé. Il répond **OUI** s'il en trouve un, et **INCONNU** si le budget est épuisé. Nous l'avons lancé avec un budget de **300 tentatives** et la graine **101**.

| Instance       | K   | V   | Réponse     | Tentatives utilisées        | Témoin                   |
| -------------- | --- | --- | ----------- | --------------------------- | ------------------------ |
| `cours_3`      | 6   | 10  | **OUI**     | 1 sur 300                   | `[1, 2]` (objets B et C) |
| `impossible_3` | 6   | 11  | **INCONNU** | 300 sur 300 (budget épuisé) | aucun                    |

- Sur `cours_3`, la toute première tentative a réussi. Le solveur s'est arrêté tout de suite, sans utiliser le reste du budget.
- Sur `impossible_3` (mêmes objets, V = 11), aucune des 300 tentatives n'a réussi. Le solveur a utilisé tout son budget et a répondu INCONNU, sans témoin.

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

Notre solveur ne fait que **tirer au hasard** : il n'examine pas toutes les combinaisons possibles. Quand toutes ses tentatives échouent, il sait seulement une chose : « je n'ai rien trouvé avec ce budget ». C'est pourquoi il répond INCONNU et non NON.

- **Ce que l'on peut conclure :**
    - Une réponse **OUI** est **certaine**. Le témoin est vérifié par `valider` (poids ≤ K et valeur ≥ V), donc la solution existe vraiment.
    - Une réponse INCONNU indique seulement que le solveur n'a pas trouvé de solution avec ce budget.

- **Ce que l'on ne peut pas conclure :**
    - On ne peut pas affirmer qu'**aucune solution n'existe**. Le solveur a pu manquer la solution par malchance, ou son budget était trop petit.
    - Plus le budget est grand, plus le doute diminue, mais il ne disparaît jamais complètement.

- **Sur `impossible_3` (V = 11) :** nous savons que le problème est impossible, car la meilleure valeur avec K = 6 est 10 (B et C). Mais c'est notre **raisonnement** qui le démontre, pas le solveur. Du point de vue du solveur, la seule réponse honnête reste INCONNU.

En résumé : un témoin **prouve** le OUI, mais l'absence de témoin **ne prouve pas** le NON.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- **Premier choix du glouton par valeur :** le gros objet, car sa valeur (19) est la plus grande (contre 5 pour les petits).
  **Conséquence sur le remplissage :** le sac pèse 9, il reste 1 de place. Aucun petit objet (poids 2) ne rentre. La valeur finale est 19 < 25 : **échec à chaque tentative**. Le glouton par valeur est donc prévu à **0 %** de succès.

- **Premier choix du glouton par densité :** un petit objet. Sa densité est 5/2 = 2,5, contre 19/9 ≈ 2,11 pour le gros. Les cinq petits ont le même score : le glouton en tire un au hasard parmi eux, ce qui ne change rien au résultat.
  **Conséquence sur le remplissage :** après un petit objet (poids 2), le gros (9) ne rentre plus (2 + 9 = 11 > 10). Le glouton prend alors les autres petits : 5 × 2 = 10 de poids et 5 × 5 = 25 de valeur, donc **succès à chaque tentative**. Le glouton par densité est prévu à **100 %** de succès.

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

Notre fonction `choisir` reçoit la liste des candidats (les objets admissibles), les scores, la température T et le générateur `rng`. Elle tire **un seul** nombre `u = rng.random()`, uniforme dans [0, 1[, par choix. Elle traite ensuite trois cas.

1. **Uniforme (pas de scores) :** on renvoie le candidat à la position `int(u × nombre de candidats)`. Chaque candidat reçoit une tranche de même taille.

2. **Glouton (T = 0) :**
    - On calcule le meilleur score m parmi les candidats.
    - On garde les candidats dont le score vaut m.
    - On en tire un de façon uniforme avec `u`, à la position `int(u × nombre de meilleurs)`. Cela gère les égalités.

3. **Softmax (T > 0) :**
    - **Probabilités :** m = score maximal parmi les candidats, puis aᵢ = exp((qᵢ − m) / T) et Pᵢ = aᵢ / Σ aⱼ. On soustrait m pour éviter des nombres énormes dans `exp`, sans changer les probabilités. Le meilleur candidat a toujours aᵢ = 1.
    - **Cumul :** on parcourt les candidats dans l'ordre et on additionne les Pᵢ. On renvoie le **premier** candidat dont le cumul est **strictement supérieur** à `u`.
    - **Arrondis :** à cause des arrondis, le cumul final peut valoir 0,9999999 au lieu de 1 et ne jamais dépasser `u` (par exemple si u est très proche de 1). Dans ce cas, on renvoie le **dernier candidat** de la liste.

```python

import math

def choisir(rng, candidats, scores, T):
    """Choisit un candidat selon le glouton ou le softmax."""

    if not candidats:
        return None

    if T < 0:
        raise ValueError("La temperature doit etre positive ou nulle")

    # tirage aleatoire
    u = rng.random()

    # tirage uniforme
    if scores is None:
        return candidats[int(u * len(candidats))]

    scores_candidats = [scores[i] for i in candidats]

    # glouton
    if T == 0:
        meilleur_score = max(scores_candidats)

        meilleurs = [
            candidats[k]
            for k in range(len(candidats))
            if scores_candidats[k] == meilleur_score
        ]

        position = int(u * len(meilleurs))

        return meilleurs[position]

    # softmax
    m = max(scores_candidats)

    poids = [
        math.exp((q - m) / T)
        for q in scores_candidats
    ]

    total = sum(poids)

    probabilites = [
        a / total
        for a in poids
    ]

    cumul = 0.0

    for k in range(len(candidats)):
        cumul += probabilites[k]

        if cumul > u:
            return candidats[k]

    # Protection contre les erreurs d'arrondi
    return candidats[-1]
```

Avec un seul tirage de `u` par choix et une graine fixée, nos résultats sont reproductibles.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

Au premier tirage, les trois objets sont admissibles (F = {A, B, C}).

Densités : A = 7/4 = 1,75 ; B = C = 5/3 ≈ 1,6667. Le meilleur score est m = 1,75.

| Objet | Densité qᵢ | aᵢ = exp((qᵢ − m)/T)  | Pᵢ = aᵢ / Σ aⱼ               | Cumul  |
| ----- | ---------- | --------------------- | ---------------------------- | ------ |
| A     | 1,75       | exp(0) = 1            | 1 / 1,8692 ≈ **0,5350**      | 0,5350 |
| B     | 1,6667     | exp(−0,8333) ≈ 0,4346 | 0,4346 / 1,8692 ≈ **0,2325** | 0,7675 |
| C     | 1,6667     | exp(−0,8333) ≈ 0,4346 | 0,4346 / 1,8692 ≈ **0,2325** | 1,0000 |

Détail du calcul :

- Pour B et C : (1,6667 − 1,75) / 0,10 = −0,0833 / 0,10 = −0,8333, donc a = exp(−0,8333) ≈ 0,4346.
- Somme des aⱼ : 1 + 0,4346 + 0,4346 = 1,8692.

Somme des probabilités : 0,5350 + 0,2325 + 0,2325 = **1** · Objet tiré pour u = 0,60 : **B**.

Raison : on parcourt les cumuls dans l'ordre A, B, C. Le cumul de A (0,5350) n'est pas strictement supérieur à 0,60. Le cumul de B (0,7675) l'est, donc on renvoie B.

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

Liste fixe : A, B, C avec les densités brutes de `cours_3` (1,75 ; 1,6667 ; 1,6667) et T = 0,10. Nous avons fait **100 000 tirages** avec la graine 101.

| Objet | Probabilité attendue | Fréquence observée      |
| ----- | -------------------- | ----------------------- |
| A     | 0,5350               | 0,5323 (53 225 tirages) |
| B     | 0,2325               | 0,2349 (23 490 tirages) |
| C     | 0,2325               | 0,2329 (23 285 tirages) |

Les fréquences observées sont proches des probabilités attendues (écart inférieur à 0,3 point). Notre tirage pondéré est donc correct.

Mesures sur `qualite_6` (scores normalisés) :

K = 10, V = 25. Graines 101, 202 et 303, avec 300 tentatives par graine (900 au total par politique).

| Politique           | Succès / tentatives | Taux   |
| ------------------- | ------------------- | ------ |
| Uniforme            | 755 / 900           | 83,9 % |
| Glouton par valeur  | 0 / 900             | 0 %    |
| Glouton par densité | 900 / 900           | 100 %  |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

Oui, les deux gloutons se sont comportés exactement comme prévu.

- **Glouton par valeur : 0 % (prévu 0 %).** Il prend toujours le gros objet (valeur 19) en premier. Le poids monte à 9 et aucun petit objet (poids 2) ne rentre plus. La valeur reste à 19, inférieure à 25.
- **Glouton par densité : 100 % (prévu 100 %).** Les petits objets ont la meilleure densité (5/2 = 2,5 contre 19/9 ≈ 2,11). Il les prend tous : poids 10 et valeur 25, donc la cible est atteinte à chaque fois.
- **Uniforme : 83,9 % (prévu 5/6 ≈ 83,3 %).** Il échoue seulement quand il tire le gros objet en premier, avec une probabilité de 1/6. La mesure est très proche de la prévision.

**Comparaison des deux qualités :** la valeur seule est trompeuse, car elle ignore la place que l'objet prend dans le sac. La densité (valeur par unité de poids) tient compte de la capacité. Elle est ici bien meilleure : 100 % contre 0 %. Les deux gloutons sont déterministes (0 % ou 100 %), alors que l'uniforme donne un résultat intermédiaire.

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

Instance : A (4, 7), B (3, 5), C (3, 5) et sept objets « petits » (3, 1). K = 6 et V = 10. La **seule** solution est {B, C} : il faut tirer B et C aux deux premiers tirages, dans n'importe quel ordre.

- **Si le tirage favorise presque toujours le plus grand score :**
    - Le meilleur score est celui de A (densité 1,75, contre 1,67 pour B et C). On tire donc presque toujours A en premier.
    - Le poids passe à 4. Il reste 2 de place, et tous les autres objets pèsent 3 : plus rien ne rentre. La valeur est 7 < 10 : **échec**.
    - Le glouton pur (T = 0) est donc prévu à **0 %** de succès.

- **Si les dix objets sont presque équiprobables (uniforme ou T très grand) :**
    - Au 1er tirage, on tire B ou C avec une probabilité de 2/10. Au 2e tirage, il reste 8 candidats (le partenaire et les 7 petits ; A ne rentre plus). Il faut tomber sur le partenaire : 1/8.
    - P(succès) = 2 × (1/10) × (1/8) = 1/40 = **2,5 %**.
    - On risque de choisir un petit objet de valeur 1 : la cible 10 devient inatteignable. C'est aussi un **échec** presque certain.

**Conclusion avant mesure :** les deux extrêmes échouent, donc le meilleur réglage devrait se trouver **entre les deux**, avec une température moyenne.

### Question 7 : mesures (graines 101, 202, 303 ; 300 tentatives par graine)

Scores : densités normalisées par min-max (A = 1, B = C ≈ 0,941, petits objets = 0). Chaque réglage utilise les mêmes graines et 300 tentatives par graine, soit 900 tentatives au total. Les lignes brutes (une par réglage et par graine) sont dans `	mesures_compromis/mesures_compromis10.csv`.

| Réglage                     | Succès / tentatives (total des 3 graines) | Taux       |
| --------------------------- | ----------------------------------------- | ---------- |
| Uniforme                    | 20 / 900                                  | 2,2 %      |
| Glouton par densité (T = 0) | 0 / 900                                   | 0 %        |
| T = 0,05                    | 341 / 900                                 | 37,9 %     |
| T = 0,15                    | 503 / 900                                 | **55,9 %** |
| T = 0,30                    | 390 / 900                                 | 43,3 %     |
| T = 0,70                    | 121 / 900                                 | 13,4 %     |
| T = 2                       | 42 / 900                                  | 4,7 %      |

Ces mesures sont proches des valeurs théoriques calculées exactement : 2,5 % (uniforme), 0 % (glouton), 38,1 %, 56,5 %, 43,6 %, 14,4 % et 5,0 % pour les cinq températures. La courbe a bien une forme **en cloche**, avec un maximum à **T = 0,15**.

### Question 8 : courbe et analyse

![Taux de succès en fonction de T](courbe_temperature.png)

La courbe montre le taux de succès du softmax selon T (échelle logarithmique), avec la référence uniforme (2,2 %, en pointillés gris) et le glouton (0 %).

**Meilleur réglage essayé :** **T = 0,15**, avec **503 succès sur 900 tentatives, soit 55,9 %**. C'est environ 25 fois mieux que l'uniforme (2,2 %). Le glouton (0 %) est le pire réglage.

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

La seule solution est {B, C}. Il faut donc réussir **deux tirages** de suite.

- **Premier tirage :** il faut éviter A.
    - A a le meilleur score (1), B et C un peu moins (0,94), et les sept petits objets 0.
    - Si T est trop petit (glouton, T = 0), A est toujours tiré ; à T = 0,05, il l'est environ 62 % du temps. Le sac est alors bloqué : il reste 2 de place, et tous les autres objets pèsent 3.
    - Il faut donc un T assez grand pour que B et C aient une vraie chance (environ 29% chacun à T = 0,15). Il ne faut pas pour autant que les petits objets soient tirés.

- **Deuxième tirage :** il faut bien choisir le partenaire.
    - Après B, les objets admissibles sont C et les 7 petits objets (A ne rentre plus : 3 + 4 = 7 > 6). Il y a 8 candidats, dont un seul bon.
    - Si T est trop grand (T = 0,70 ou 2), les 8 candidats ont presque la même probabilité. C n'a qu'environ 35 % de chance à T = 0,70 et 19 % à T = 2., et un petit objet (valeur 1) rend la cible 10 impossible.
    - Il faut donc un T assez petit pour que C écrase les petits objets (à T = 0,15, C est choisi dans plus de 90 % des cas).

**Compromis :** les deux tirages demandent des températures opposées. Le 1er tirage veut un T plus grand (pour écarter A), le 2e veut un T plus petit (pour repérer C). Le maximum est au milieu, à T = 0,15, d'où la forme en cloche.

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : `mesures_approfondissement.csv` (une ligne par famille, taille n, fraction d'optimum, politique et graine).

Protocole : politiques = uniforme, glouton par densité, softmax T = 0,15 (densités normalisées) ; familles `independante_n` et `correlee_n` ; n = 12, 24, 48 ; cible = ⌈fraction × optimum⌉ avec fraction = 70 %, 90 %, 100 % ; graines 101, 202, 303 ; 300 tentatives par graine.

1. Deux cibles sur la même instance : … (à compléter avec le CSV : par exemple 70 % contre 100 % de l'optimum sur `independante_24`, pour chaque politique).
2. Les trois tailles à fraction d'optimum fixée : … (à compléter : n = 12, 24, 48 à 90 %, par exemple).
3. Comparaison des deux familles : … (à compléter : indépendante contre corrélée, à n et fraction égaux).
4. Effet de la taille, conclusion : … (à rédiger seulement après avoir comparé les deux familles, avec les chiffres du CSV).
5. Comment interpréter un taux mesuré de 0 % :

## Un taux de 0 % veut dire « aucun succès sur les tentatives faites ». Cela ne prouve pas que la solution n'existe pas. Pour une cible à 100 % de l'optimum, la solution existe (l'optimum est fourni), mais elle peut être très rare : le solveur n'a pas eu de chance avec ce budget. Un glouton, qui est déterministe (aux égalités près), donne 0 % ou 100 % : il suit toujours le même chemin, donc s'il échoue une fois, il échoue toujours. Pour distinguer « très rare » de « impossible », il faut augmenter le budget, changer la température, ou utiliser une méthode exacte. Pour une cible à 70 %, un 0 % serait plus surprenant et signalerait plutôt un bug ou une politique mal adaptée.

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

Le tirage softmax avec température (calcul des probabilités, puis cumul comparé à un `u` tiré dans [0, 1[) serait réutilisable tel quel pour choisir le prochain token parmi les mots possibles. Les scores ne viendraient plus d'une formule comme la densité, mais du modèle de langage lui-même : ce sont ses « logits », calculés par le réseau de neurones à partir du texte déjà écrit.

---

## 6. Conclusion

Aucune stratégie n'est la meilleure partout : cela dépend de l'instance. Les chiffres viennent de nos CSV (graines 101, 202, 303 ; 300 tentatives par graine, soit 900 par réglage).

- **Sur `cours_3`** (uniforme) : 602 succès sur 900, soit 66,9 %, pour une prédiction de 66,7 %.
- **Sur `qualite_6`**, le glouton par densité est le meilleur : 900/900 (100 %), contre 755/900 (83,9 %) pour l'uniforme et 0/900 (0 %) pour le glouton par valeur. La densité tient compte du poids, la valeur seule non : le glouton par valeur prend le gros objet (9, 19) et bloque le sac.
- **Sur `compromis_10`**, le softmax à **T = 0,15** est le meilleur réglage essayé : 503/900 (55,9 %). Il bat l'uniforme (20/900, 2,2 %) et le glouton par densité (0/900, 0 %). Le glouton échoue parce qu'il tire A en premier, ce qui bloque le sac. L'uniforme échoue parce qu'il choisit trop souvent un petit objet de valeur 1.
- **Forme de la courbe :** le taux de succès monte puis redescend selon T : 37,9 % (T = 0,05), 55,9 % (0,15), 43,3 % (0,30), 13,4 % (0,70), 4,7 % (2). Une température moyenne est un compromis entre éviter le piège du meilleur score et ne pas choisir au hasard.

**Conclusion générale :** avec un budget fixé, le softmax à température moyenne est le plus robuste quand le meilleur score est un piège, comme sur `compromis_10`. Le glouton par densité suffit quand le meilleur score mène à la solution, comme sur `qualite_6`. L'uniforme est la référence : il réussit surtout quand les solutions sont fréquentes (66,9 % sur `cours_3`) et très peu quand elles sont rares (2,2 % sur `compromis_10`).

## **Limites :** ces résultats portent sur de très petites instances (3 à 10 objets). Un résultat INCONNU ne prouve jamais qu'il n'y a pas de solution. L'approfondissement (instances plus grandes) n'est pas traité ici : il faut ajouter nos propres mesures si nous le faisons.

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre  | Outil (nom, version ou modèle)                                         | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
| ------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------ | --------------------------------------------------- |
| Njara   | ChatGPT https://chatgpt.com/share/6b100fb2-f2cc-83ea-9663-dea2c2198cab | comprendre, concevoir, coder, déboguer, rédiger                    | partie I                                            |
| Irene   | ChatGPT https://chatgpt.com/share/6b1012a0-213c-83ea-a877-a53b839a59e4 | comprendre, concevoir, coder, déboguer, rédiger                    | partie II                                           |
| Milenah | ChatGPT https://chatgpt.com/share/6b10159a-3388-83e9-a43a-f0fa871d9f64 | comprendre, concevoir, coder, déboguer, rédiger                    | partie III                                          |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. « allons tout de suite a la partie 3 de notre hackathon car c'est ma part. »

2. « Je souhaite avancer étape par étape dans la réalisation de ma partie, comprendre les algorithmes et écrire le code progressivement, avec des corrections avant de continuer. »

3. « nous devront completer dans un fichier readme »

### Ce que nous avons fait des réponses

| Partie   | Repris tel quel                                                                                                                                                                                | Modifié (comment, pourquoi)                                                                                                                                                                                                    | Rejeté (pourquoi)                                            |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------ |
| Partie 1 | Les explications de l'énoncé et le déroulement de `tentative` sur `cours_3` (sac vide, test de la cible, liste des candidats, arrêt si la liste est vide) ; calculs à la main de la question 1 | [à vérifier : ce qui a été adapté dans `functionTentative.py` / `functionValider.py`, et pourquoi]                                                                                                                             | [à vérifier : une suggestion ignorée, sinon écrire « Rien »] |
| Partie 2 | La démarche en étapes de `choisir` (cas liste vide, puis glouton avec `max`) ; le code de l'étape 1 ecrit a la main, validé tel quel                                                           | [à vérifier : la suite de `choisir` (softmax, cumul, `u` unique) telle qu'elle est dans `functionChoisir2.py`]                                                                                                                 | [à vérifier : sinon « Rien »]                                |
| Partie 3 | La structure de la liste `politiques` (nom, scores, température) et la boucle politique → graine → tentatives                                                                                  | Paramètres corrigés d'après l'énoncé : graines `[0, 1, 2, 3, 4]` → `[101, 202, 303]`, 1000 → 300 tentatives par graine, températures 0.1 / 0.2 / 0.5 / 1.0 → 0,05 / 0,15 / 0,30 / 0,70 / 2, pour respecter le protocole imposé | [à vérifier : sinon « Rien »]                                |

### Comment nous avons vérifié

- **Calculs à la main** : pour la question 1 (`cours_3`, K = 6, V = 10), nous avons calculé à la main le poids et la valeur de chaque décision, puis comparé avec le verdict du validateur (`functionValider.py`).
- **Tests** : `testTiragePondere.py` vérifie le tirage pondéré. [Préciser ce qui est testé : fréquences observées vs probabilités attendues, nombre de tirages.]
- **Comparaison avec la théorie** : [Préciser, par ex. taux de succès mesuré (`tauxDeSucces.py`) vs prédiction de 1/3 par objet au premier tirage.]
- **Erreur ou limite repérée dans une réponse d'IA** : [À compléter : quelle réponse, quelle erreur, comment vous l'avez détectée, comment vous l'avez corrigée.] Si aucune n'a été repérée : « Nous n'avons pas repéré d'erreur dans les réponses d'IA que nous avons utilisées. »

---

## 8. Répartition du travail

| Membre  | Contributions principales (parties, fichiers, fonctions) |
| ------- | -------------------------------------------------------- |
| Njara   | PARTIE 1                                                 |
| Irene   | PARTIE 2                                                 |
| Milenah | PARTIE 3                                                 |

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

lecon pedagogique (pdf)

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre  | Date     |
| ------- | -------- |
| Njara   | 03/12/26 |
| Irène   | 03/12/26 |
| Milenah | 03/12/26 |

```

```
