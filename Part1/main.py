from algo import taux_succes, solveur_budget

MAX_TENTATIVE = 300
cours_3 = [
    (4, 7),
    (3, 5),
    (3, 5)
]
K = 6
V = 10

# mesure du taux de succès sur "cours_3" pour différentes graines
graines = [101, 202, 303]
for graine in graines:
    print(f"Taux de succès pour graine {graine} :", taux_succes(cours_3, K, V, MAX_TENTATIVE, graine) * 100, "%")

## test du solveur à budget de 300 tentatives sur "impossible_3" = cours_3 avec V = 11
V = 11
print("Résultat du solveur à budget de 300 tentatives sur impossible_3 :", solveur_budget(cours_3, K, V, MAX_TENTATIVE, graines[0]))