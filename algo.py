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
