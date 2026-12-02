import math
import random
import csv
import matplotlib.pyplot as plt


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
        return [obj[1] / obj[0] for obj in objects]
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
        meilleurs = [
            i for i in candidats
            if scores[i] == meilleur
        ]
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
    maximum = max(scores[i] for i in candidats)

    poids = [
        math.exp((scores[i] - maximum) / T)
        for i in candidats
    ]

    total = sum(poids)

    return [p / total for p in poids]


# QUESTION 6

print("Qualités par densité :", qualites("densite", objets))
print("Choix :", choix_glouton(qualites("valeur", objets)))

candidats = list(range(len(objets)))
scores = qualites("valeur", objets)

print("Choisir =", choisir(candidats, scores, 0.10, rng))


# Vérification du Softmax avec 100 000 tirages

scores = qualites("densite", objets)
candidats = list(range(len(objets)))

T = 0.10
probabilites = proba(T, scores, candidats)

print("\nProbabilités théoriques :")

for i, p in enumerate(probabilites):
    print("Objet", i, ":", round(p * 100, 2), "%")

tirages = 100000
compteurs = [0] * len(objets)

for i in range(tirages):
    choix = choisir(candidats, scores, T, rng)
    compteurs[choix] += 1

print("\nFréquences observées :")

for i in range(len(objets)):
    frequence = compteurs[i] / tirages * 100
    print("Objet", i, ":", round(frequence, 2), "%")


# Comparaison des stratégies sur qualite_6

K = 10
V = 25
graines = [101, 202, 303]


def tentative(mode, rng):
    indices = []
    poids_total = 0
    valeur_totale = 0

    if mode == "uniforme":
        scores = None
    else:
        scores = qualites(mode, objets)

    while valeur_totale < V:

        candidats = [
            i for i in range(len(objets))
            if i not in indices
            and poids_total + objets[i][0] <= K
        ]

        if not candidats:
            return False

        if mode == "uniforme":
            choix = rng.choice(candidats)

        elif mode == "valeur":
            choix = choisir(candidats, scores, 0, rng)

        elif mode == "densite":
            choix = choisir(candidats, scores, 0, rng)

        indices.append(choix)
        poids_total += objets[choix][0]
        valeur_totale += objets[choix][1]

    return True

# test


for mode in ["uniforme", "valeur", "densite"]:

    total_succes = 0

    for graine in graines:
        rng = random.Random(graine)
        succes = 0

        for i in range(300):
            if tentative(mode, rng):
                succes += 1

        total_succes += succes

        print(
            mode,
            "Graine :", graine,
            "Succès :", succes,
            "Taux :", round(succes / 300 * 100, 2), "%"
        )

    print(
        "Total :", total_succes,
        "/ 900",
        "Taux global :",
        round(total_succes / 900 * 100, 2),
        "%"
    )


# PARTIE 3 - QUESTION 7

compromis_objets = [
    (4, 7),
    (3, 5),
    (3, 5),
    (3, 1),
    (3, 1),
    (3, 1),
    (3, 1),
    (3, 1),
    (3, 1),
    (3, 1)
]

K3 = 6
V3 = 10

graines3 = [101, 202, 303]


# Normalisation des qualités

def normaliser(scores):
    minimum = min(scores)
    maximum = max(scores)

    if maximum == minimum:
        return [1 for s in scores]

    return [
        (s - minimum) / (maximum - minimum)
        for s in scores
    ]


densites = qualites("densite", compromis_objets)
scores3 = normaliser(densites)

print("Densités :", densites)
print("Densités normalisées :", scores3)


# Fonction de tentative pour compromis_10

def tentative_compromis(T, rng, uniforme=False):

    indices = []
    poids_total = 0
    valeur_totale = 0

    while valeur_totale < V3:

        candidats = [
            i for i in range(len(compromis_objets))
            if i not in indices
            and poids_total + compromis_objets[i][0] <= K3
        ]

        if not candidats:
            return False

        if uniforme:
            choix = rng.choice(candidats)
        else:
            choix = choisir(candidats, scores3, T, rng)

        indices.append(choix)

        poids_total += compromis_objets[choix][0]
        valeur_totale += compromis_objets[choix][1]

    return True


# Réglages à tester

reglages = [
    ("uniforme", None),
    ("glouton", 0),
    ("softmax_0.05", 0.05),
    ("softmax_0.15", 0.15),
    ("softmax_0.30", 0.30),
    ("softmax_0.70", 0.70),
    ("softmax_2", 2)
]


resultats = []

for nom, T in reglages:

    for graine in graines3:

        rng = random.Random(graine)
        succes = 0

        for i in range(300):

            if nom == "uniforme":
                resultat = tentative_compromis(
                    None, rng, uniforme=True
                )
            else:
                resultat = tentative_compromis(T, rng)

            if resultat:
                succes += 1

        taux = succes / 300 * 100

        resultats.append({
            "reglage": nom,
            "temperature": T,
            "graine": graine,
            "succes": succes,
            "tentatives": 300,
            "taux": taux
        })

        print(
            nom,
            "| Graine :", graine,
            "| Succès :", succes,
            "| Taux :", round(taux, 2), "%"
        )


# Enregistrement des résultats dans un CSV

with open("resultats_compromis10.csv", "w", newline="") as fichier:

    colonnes = [
        "reglage",
        "temperature",
        "graine",
        "succes",
        "tentatives",
        "taux"
    ]

    writer = csv.DictWriter(fichier, fieldnames=colonnes)

    writer.writeheader()
    writer.writerows(resultats)

print("\nFichier CSV créé : resultats_compromis10.csv")


# PARTIE 3 - QUESTION 8


# Calcul des taux de réussite globaux

taux_globaux = {}

for nom, T in reglages:

    lignes = [
        r for r in resultats
        if r["reglage"] == nom
    ]

    total_succes = sum(r["succes"] for r in lignes)
    total_tentatives = sum(r["tentatives"] for r in lignes)

    taux = total_succes / total_tentatives * 100

    taux_globaux[nom] = taux

    print(
        nom,
        ":",
        total_succes,
        "/",
        total_tentatives,
        "=",
        round(taux, 2),
        "%"
    )


# Tracé de la courbe du taux de réussite

temperatures = [0, 0.05, 0.15, 0.30, 0.70, 2]

taux_temperature = [
    taux_globaux["glouton"],
    taux_globaux["softmax_0.05"],
    taux_globaux["softmax_0.15"],
    taux_globaux["softmax_0.30"],
    taux_globaux["softmax_0.70"],
    taux_globaux["softmax_2"]
]

taux_uniforme = taux_globaux["uniforme"]


plt.figure(figsize=(9, 5))

plt.plot(
    temperatures,
    taux_temperature,
    marker="o",
    label="Glouton et Softmax"
)

plt.axhline(
    y=taux_uniforme,
    linestyle="--",
    label="Référence uniforme"
)

plt.xlabel("Température T")
plt.ylabel("Taux de réussite (%)")
plt.title("Taux de réussite selon la température")

plt.xticks(temperatures)
plt.grid(True)
plt.legend()

plt.savefig("courbe_temperature.png")
plt.show()

print("\nGraphique créé : courbe_temperature.png")