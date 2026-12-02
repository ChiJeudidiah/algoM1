import random


def valider(objects, K, V, indices):
    if len(set(indices)) != len(indices):
        return False
    if any(type(i) is not int or i < 0 or i >= len(objects) for i in indices):
        return False
    poids = sum(objects[i][0] for i in indices)
    valeur = sum(objects[i][1] for i in indices)
    return poids <= K and valeur >= V


def choisir(candidats, rng):
    if candidats is None or len(candidats) == 0:
        return None
    return rng.choice(candidats)


def tentative(objects, K, V, graine):
    rng = random.Random(graine)
    indices = []
    while True:
        valeur_totale = sum(objects[i][1] for i in indices)
        if valeur_totale >= V:
            if valider(objects, K, V, indices):
                return indices

        poids_total = sum(objects[i][0] for i in indices)

        candidats = []
        for j in range(len(objects)):
            if j not in indices:
                poids = objects[j][0]
                if poids_total + poids <= K:
                    candidats.append(j)
        if not candidats:
            return None

        indice = choisir(candidats, rng)
        indices.append(indice)


def taux_success(objects, K, V, totalTentatives, graine):
    succes = 0
    rng = random.Random(graine)
    for _ in range(totalTentatives):
        resultat = tentative(objects, K, V, rng)
        if resultat is not None:
            succes += 1
    return succes / totalTentatives


def solveur_budget(objects, K, V, budget, graine):
    rng = random.Random(graine)
    for i in range(budget):
        resultat = tentative(objects, K, V, rng)
        if resultat is not None:
            return "OUI", resultat
    return "INCONNU", None
