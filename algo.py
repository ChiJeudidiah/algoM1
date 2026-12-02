import json
import math
import random


def charger_instance(chemin):
    """Lit un fichier JSON d'instance -> (objets, K, V)."""
    with open(chemin, encoding="utf-8") as f:
        d = json.load(f)
    return [tuple(o) for o in d["objets"]], d["capacite"], d["cible"]


def valider(objets, K, V, indices):
    if len(set(indices)) != len(indices):
        return False
    if any(type(i) is not int or i < 0 or i >= len(objets) for i in indices):
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V


def qualites(objets, mode="densite"):
    if mode == "densite":
        return [v / w for w, v in objets]
    if mode == "valeur":
        return [v for _, v in objets]
    raise ValueError(f"Mode inconnu : {mode}")


def normaliser(scores):
    """Normalisation min-max dans [0, 1], une fois par instance."""
    mn, mx = min(scores), max(scores)
    if mx == mn:
        return [1.0] * len(scores)
    return [(s - mn) / (mx - mn) for s in scores]


def proba(T, scores, candidats):
    m = max(scores[i] for i in candidats)
    poids = [math.exp((scores[i] - m) / T) for i in candidats]
    total = sum(poids)
    return [p / total for p in poids]


def choisir(candidats, scores, T, rng):
    """scores=None -> uniforme ; T=0 -> glouton ; T>0 -> softmax."""
    if not candidats:
        return None
    if scores is None:
        return rng.choice(candidats)
    if T == 0:
        meilleur = max(scores[i] for i in candidats)
        return rng.choice([i for i in candidats if scores[i] == meilleur])
    u = rng.random()                      # un seul tirage de u par choix
    cumul = 0.0
    for i, p in zip(candidats, proba(T, scores, candidats)):
        cumul += p
        if u < cumul:
            return i
    return candidats[-1]


def tentative(objets, K, V, scores, T, rng):
    # Une tentative depuis le sac vide. Retourne les indices ou None
    indices, poids, valeur = [], 0, 0
    while valeur < V:
        candidats = [j for j in range(len(objets))
                     if j not in indices and poids + objets[j][0] <= K]
        if not candidats:
            return None
        j = choisir(candidats, scores, T, rng)
        indices.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]
    return indices if valider(objets, K, V, indices) else None


def compter_succes(objets, K, V, scores, T, graine, n_tentatives=300):
    rng = random.Random(graine)           # créé UNE fois par série
    return sum(tentative(objets, K, V, scores, T, rng) is not None
               for _ in range(n_tentatives))


def solveur_budget(objets, K, V, scores, T, graine, budget):
    rng = random.Random(graine)
    for _ in range(budget):
        temoin = tentative(objets, K, V, scores, T, rng)
        if temoin is not None:
            return "OUI", temoin
    return "INCONNU", None