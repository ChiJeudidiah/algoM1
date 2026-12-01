import random

objets = [
    (4, 7),
    (3, 5),
    (3, 5)
]


K = 6
V = 10
rng = random.Random(303)


def valider(K, V, indices):
    if len(set(indices)) != len(indices):
        return False
    if any(type(i) is not int or i < 0 or i >= len(objets) for i in indices):
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V


def choisir(candidats, rng):
    if candidats is None or len(candidats) == 0:
        return None
    return rng.choice(candidats)


def tentative(K, V, rng):
    indices = []
    while True:
        valeur_totale = sum(objets[i][1] for i in indices)
        if valeur_totale >= V:
            if valider(K, V, indices):
                return indices

        poids_total = sum(objets[i][0] for i in indices)

        candidats = []
        for j in range(len(objets)):
            if j not in indices:
                poids = objets[j][0]
                if poids_total + poids <= K:
                    candidats.append(j)
        if not candidats:
            return None

        indice = choisir(candidats, rng)
        indices.append(indice)


def taux_success(totalTentatives):
    succes = 0
    for _ in range(totalTentatives):
        resultat = tentative(K, V, rng)
        if resultat is not None:
            succes += 1
    return succes / totalTentatives


def solveur_budget(K, V, budget, rng):

    for i in range(budget):
        resultat = tentative(K, V, rng)
        if resultat is not None:
            return "OUI", resultat

    return "INCONNU", None


print("Taux de succès :", taux_success(300))

# resultat = tentative(objets, K, V, rng)

# if resultat is not None:
#     print("Solution trouvée :", resultat)
# else:
#    print("Aucune solution trouvée.")


