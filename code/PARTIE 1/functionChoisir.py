def choisir(rng, candidats):
    """Tire uniformément un indice parmi les candidats."""
    return candidats[int(rng.random() * len(candidats))]