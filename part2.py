import math
import random

objets = [
    (9, 19),
    (2, 5),
    (2, 5),
    (2, 5),
    (2, 5),
    (2, 5)
]
rng = random.Random(303)


def qualites(mode, objects):
    if mode == "densite":
        return [obj[1]/obj[0] for obj in objects]
    elif mode == "valeur":
        return [obj[1] for obj in objects]
    else:
        raise ValueError("Mode inconnu : {}".format(mode))


def choix_glouton(qualites):
    return max(range(len(qualites)), key=lambda i: qualites[i])


def choisir(candidats, scores, T, rng):
    if not candidats:
        return None

    # Cas 1 : glouton
    if T == 0:
        meilleur = max(scores[i] for i in candidats)
        meilleurs = [i for i in candidats if scores[i] == meilleur]
        return rng.choice(meilleurs)

    # Cas 2 : Softmax
    probabilites = proba(T, scores, candidats)

    # Tirage aléatoire
    u = rng.random()
    cumul = 0
    for i, probabilite in zip(candidats, probabilites):
        cumul += probabilite
        if u < cumul:
            return i
    return candidats[-1]


def proba(T, scores, candidats):
    maximum = choix_glouton(scores)
    poids = [math.exp((scores[i]-maximum) / T) for i in range(len(candidats))]
    total = sum(poids)
    return [p / total for p in poids]


print("Qualités par densité :", qualites("densite", objets))
print("Choix :", choix_glouton(qualites("valeur", objets)))
print("choisir=", choisir(objets, qualites("valeur", objets), 0.10, rng))