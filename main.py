import argparse
import csv
import random
import matplotlib.pyplot as plt

from algo import (qualites, normaliser, proba, choisir, compter_succes, solveur_budget)

graines = [101, 202, 303]
MAX_TENTATIVES = 300

COURS_3 = ([(4, 7), (3, 5), (3, 5)], 6, 10)
IMPOSSIBLE_3 = (COURS_3[0], 6, 11)
QUALITE_6 = ([(9, 19)] + [(2, 5)] * 5, 10, 25)
COMPROMIS_10 = ([(4, 7), (3, 5), (3, 5)] + [(3, 1)] * 7, 6, 10)


def partie1():
    objets, K, V = COURS_3
    for g in graines:
        s = compter_succes(objets, K, V, None, None, g, MAX_TENTATIVES)
        print(f"cours_3 uniforme, graine {g} : {s}/{MAX_TENTATIVES} = {s/MAX_TENTATIVES:.2%}")
    objets, K, V = IMPOSSIBLE_3
    print("impossible_3 :", solveur_budget(objets, K, V, None, None, 101, MAX_TENTATIVES))


def question5():
    objets, _, _ = COURS_3
    scores = qualites(objets, "densite")
    cand = [0, 1, 2]
    p = proba(0.10, scores, cand)
    print("Probabilités A,B,C :", [round(x, 4) for x in p], "somme =", sum(p))
    cumul, u = 0, 0.60
    for i, x in zip(cand, p):
        cumul += x
        if u < cumul:
            print("u = 0.60 ->", "ABC"[i]); break


def question6():
    # 1) vérification du tirage pondéré sur une liste fixe
    objets, _, _ = COURS_3
    scores = qualites(objets, "densite")
    rng = random.Random(101)
    tirages = 100_000
    cpt = [0, 0, 0]
    for _ in range(tirages):
        cpt[choisir([0, 1, 2], scores, 0.10, rng)] += 1
    print("Fréquences :", [round(c / tirages, 4) for c in cpt])

    # 2) comparaison des trois stratégies sur qualite_6
    objets, K, V = QUALITE_6
    for nom, sc, T in [("uniforme", None, None),
                       ("glouton valeur", qualites(objets, "valeur"), 0),
                       ("glouton densité", qualites(objets, "densite"), 0)]:
        total = sum(compter_succes(objets, K, V, sc, T, g, MAX_TENTATIVES) for g in graines)
        print(f"{nom} : {total}/{MAX_TENTATIVES*len(graines)} = {total/(MAX_TENTATIVES*len(graines)):.2%}")


def partie3():
    objets, K, V = COMPROMIS_10
    scores = normaliser(qualites(objets, "densite"))
    reglages = [("uniforme", None, None), ("glouton", 0, scores),
                ("softmax_0.05", 0.05, scores), ("softmax_0.15", 0.15, scores),
                ("softmax_0.30", 0.30, scores), ("softmax_0.70", 0.70, scores),
                ("softmax_2", 2, scores)]
    lignes = []
    for nom, T, sc in reglages:
        for g in graines:
            s = compter_succes(objets, K, V, sc, T, g, MAX_TENTATIVES)
            lignes.append({"reglage": nom, "temperature": T, "graine": g,
                           "succes": s, "tentatives": MAX_TENTATIVES})
    with open("resultats_compromis10.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=lignes[0].keys())
        w.writeheader(); w.writerows(lignes)

    taux = {}
    for nom, _, _ in reglages:
        l = [r for r in lignes if r["reglage"] == nom]
        taux[nom] = 100 * sum(r["succes"] for r in l) / sum(r["tentatives"] for r in l)
        print(f"{nom} : {taux[nom]:.2f} %")

    noms = [n for n, _, _ in reglages if n != "uniforme"]
    Ts = [0 if n == "glouton" else float(n.split("_")[1]) for n in noms]
    plt.figure(figsize=(9, 5))
    plt.plot(Ts, [taux[n] for n in noms], marker="o", label="Glouton et softmax")
    plt.axhline(taux["uniforme"], linestyle="--", label="Référence uniforme")
    plt.xlabel("Température T"); plt.ylabel("Taux de succès (%)")
    plt.xscale("symlog", linthresh=0.05)   # lisible malgré l'écart 0.05 → 2
    plt.grid(True); plt.legend()
    plt.savefig("courbe_temperature.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("experience", choices=["partie1", "q5", "q6", "partie3", "tout"])
    a = ap.parse_args()
    exps = {"partie1": partie1, "q5": question5, "q6": question6, "partie3": partie3}
    for nom in (exps if a.experience == "tout" else [a.experience]):
        exps[nom]()