def normaliser(scores):
    """Ramene les scores entre 0 et 1."""

    minimum = min(scores)
    maximum = max(scores)

    if maximum == minimum:
        return [1 for score in scores]

    return [
        (score - minimum) / (maximum - minimum)
        for score in scores
    ]