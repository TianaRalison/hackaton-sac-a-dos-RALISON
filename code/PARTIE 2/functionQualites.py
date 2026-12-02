
def qualites(objets, critere):
    """Calcule les scores des objets selon le critère choisi."""

    if critere == "valeur":
        return [valeur for poids, valeur in objets]

    elif critere == "densite":
        return [valeur / poids for poids, valeur in objets]

    else:
        raise ValueError("Critère inconnu : valeur ou densite")
