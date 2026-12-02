<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** … (5 étudiants au plus) · **Mention et niveau :** …

| Membre (NOM, prénom)                | Compte GitHub |
| ANDRIANANTENAINA Havotra Herilanto  | https://github.com/havotraherilantoandrianantenai-source|
| BELAHY China Jeudidiah              | https://github.com/ChiJeudidiah/algoM1.git |
| RANDRIANIAINA Falimanana Lucien | https://github.com/Lucien-RANDRIANIAINA |
| RAVELONARIVO Toky Irina             | https://github.com/Toky-code123|
| RAZAFINDRAKOTO Alexandre Donald | https://github.com/DONALD0018 |

| | |
|---|---|
| **Dépôt** | https://github.com/ChiJeudidiah/algoM1.git |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui / Non |
| **Date du dernier commit** | 02/12/26 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3.12.3 |
| **Bibliothèques utilisées** |
      -json : pour lire le fichier d'instance. json.load(f) transforme le contenu du fichier en dictionnaire Python (d["objets"], d["capacite"], d["cible"]). C'est le format d'échange le plus simple pour stocker une instance du problème du sac à dos : liste d'objets (poids, valeur), capacité K et valeur cible V
      -math : pour calculer la distribution softmax : chaque candidat reçoit un poids exp((score - m) / T)
      -random : pour le tirage uniforme (rng.choice) et pour le tirage pondéré softmax (rng.random() comparé aux probabilités cumulées, c'est un tirage par « roulette »).|
| **Générateur pseudo-aléatoire** | 
      random.Random(graine) (Mersenne Twister), un générateur dédié créé une seule fois   par série de 300 tentatives, donc indépendant du générateur global et reproductible. |
| **Graines** | 101, 202, 303 |
| **Tentatives par graine et par réglage** | 300 |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
python main.py partie1  # cours_3 + solveur à budget
python main.py q5   # probabilités softmax
python main.py q6   # tirage pondéré + qualite_6
python main.py partie3  # compromis_10 → CSV + courbe
```

Organisation du dépôt (un mot par fichier ou dossier) :

algo.py                      # Algo logique 
main.py                      # Lancement
resultats_compromis10.csv    # Mesures
courbe_temperature.png       # Courbe
README.md                    # ce compte rendu

Format de nos fichiers CSV (une ligne par réglage et par graine) : 
  reglage (nom du réglage), 
  temperature (T, vide pour l'uniforme), 
  graine (101, 202 ou 303), 
  succes (nombre de tentatives réussies), 
  tentatives (300).

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)
Objets : A (w=4, v=7), B (w=3, v=5), C (w=3, v=5).

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|------------|----------|----------------------|------------------------|-----------------------------------|
| (1, 1, 0)  | {A, B}   |          7           |           12           | Invalide : poids 7 > K = 6        |
| (1, 0, 0)  |    {A}   |          4           |           7            | Invalide : valeur 7 < V = 10      |
| (0, 1, 1)  | {B, C}   |          6           |           10           | Valide : 6 ≤ 6 et 10 ≥ 10         |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Le seul ensemble valide est {B, C}. Si le premier objet tiré est A (probabilité 1/3), le sac pèse 4 et plus aucun objet n'est admissible (4 + 3 = 7 > 6) : échec. Si le premier est B ou C (probabilité 2/3), le seul candidat restant est l'autre (A est inadmissible), donc le succès est certain. Probabilité prédite : 2/3 ≈ 66,67 %.

### Questions 2 et 3 — nos choix d'implémentation

-Représentation : les objets sont une liste de tuples (poids, valeur) ; une décision x est représentée par la liste des indices des objets pris (au lieu d'un vecteur de 0/1) ; le témoin est cette liste d'indices.
-Ce que vérifie notre fonction de validation, dans l'ordre : (1) pas de doublon dans les indices ; (2) chaque indice est un entier (type(i) is int) compris entre 0 et n−1 ; (3) poids total ≤ K ; (4) valeur totale ≥ V.
-Notre tentative part du sac vide. À chaque étape, elle liste les candidats j non encore pris tels que poids + wⱼ ≤ K, en choisit un (uniformément ou selon le score) et l'ajoute. Elle s'arrête avec succès dès que la valeur atteint V (puis revalide le témoin) et avec échec (None) s'il n'y a plus de candidat avant d'atteindre V.

### Premier contrôle

| Instance  | Graine | Tentatives | Succès | Taux   |
|-----------|--------|------------|--------|---------
| `cours_3` | 101    |   300      | 196    | 65,33% |
| `cours_3` | 202    |   300      | 198    | 66%    |
| `cours_3` | 303    |   300      | 201    | 67%    |
| **Total** |  …     |   900      | 595    |        |

Écart entre notre prédiction et notre mesure, et explication :

Prédiction 66,67 % contre 66,11 % mesuré, soit un écart d'environ 0,6 point. Il est dû uniquement à la fluctuation d'échantillonnage (900 tentatives, écart-type attendu d'environ 1,6 point) : la mesure est cohérente avec la théorie.

Notre solveur à budget sur cours_3 et sur impossible_3 (budget utilisé, réponse obtenue, témoin éventuel) :

- cours_3 (budget 300, graine 101) : réponse OUI, témoin [2, 1] = {C, B} (poids 6, valeur 10).
- impossible_3 (K = 6, V = 11, budget 300, graine 101) : réponse INCONNU, aucun témoin. Les 300 tentatives ont été toutes consommées.

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

Le solveur est un algorithme aléatoire à erreur unilatérale : un « OUI » est certain car il est accompagné d'un témoin vérifié par valider. Mais un échec de toutes les tentatives ne prouve pas l'absence de solution : une solution peut exister et avoir une probabilité faible d'être tirée (cf. compromis_10, 2,1 % en uniforme). On peut seulement conclure que, avec ce budget, aucune solution n'a été trouvée. On ne peut pas conclure « NON ». Pour impossible_3, c'est bien le cas (l'ensemble complet pèse 10 > 6 et {B, C} ne vaut que 10 < 11), mais c'est un raisonnement exact qui prouve l'impossibilité, pas le solveur.

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- Premier choix du glouton par valeur : l'objet de valeur 19 (le plus grand) ; conséquence sur le remplissage : le sac pèse 9, aucun objet de poids 2 n'est admissible (9 + 2 = 11 > 10), valeur 19 < 25 : échec systématique.
- Premier choix du glouton par densité : densités 19/9 ≈ 2,11 contre 5/2 = 2,5, donc un objet (2, 5) ; conséquence sur le remplissage : on remplit avec les cinq objets (2, 5), poids 10, valeur 25 : succès systématique.

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

Pour les candidats, on calcule aᵢ = (scoreᵢ − m) / T où m est le score maximal des candidats, puis exp(aᵢ), que l'on divise par la somme pour obtenir les probabilités Pᵢ. Soustraire m évite tout dépassement de capacité de exp quand T est petit. On tire un seul u = rng.random() dans [0, 1[ par choix, on parcourt les candidats en cumulant les Pᵢ et on retourne le premier i tel que u < cumul. Si, à cause des arrondis, la somme cumulée finale est légèrement inférieure à 1 et que u la dépasse, la boucle ne retourne rien : on retourne alors le dernier candidat (candidats[-1]).

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ     | Pᵢ    | Cumul |
|-------|------------|--------|-------|-------|
|A	    |1,75	       |0	      |0,5350	|0,5350 |
|B	    |1,6667	     |−0,8333	|0,2325	|0,7675 |
|C	    |1,6667	     |−0,8333	|0,2325	|1,0000 |

Somme des probabilités : 1,0000 · Objet tiré pour u = 0,60 : B (car 0,5350 ≤ 0,60 < 0,7675).

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

| Objet | Probabilité attendue | Fréquence observée |
|-------|----------------------|--------------------|
| A     |         0,5350       |     0,5323         |
| B     |         0,2325       |     0,2349         |
| C     |         0,2325       |     0,2329         |

Mesures sur `qualite_6` (graines 101, 202, 303 ; 300 tentatives par graine) :

| Politique           | Succès / tentatives | Taux    |
|---------------------|---------------------|---------|
| Uniforme            | 	751 / 900         | 83,44 % |
| Glouton par valeur  | 	0 / 900           | 0%      |
| Glouton par densité | 	900 / 900         |	100,00 %|

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

Oui, exactement comme prévu : le glouton par valeur tombe toujours dans le piège de l'objet (9, 19) (0 %), et le glouton par densité réussit toujours (100 %). Pour l'uniforme, la théorie donne 5/6 ≈ 83,33 % (échec uniquement si le gros objet est tiré en premier, car ensuite il n'est plus admissible) ; on mesure 83,44 %. La qualité « densité » est donc ici excellente et la qualité « valeur » est trompeuse : une bonne qualité dépend de l'instance.

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

Instance compromis_10 : A (4, 7), B (3, 5), C (3, 5) et sept objets D (3, 1), K = 6, V = 10.

Avant de mesurer : si le tirage favorise presque toujours le plus grand score, on prend A (densité maximale) en premier, puis plus rien d'utile n'est admissible : échec (0 %), comme le glouton. Si les dix objets sont presque équiprobables, il faut tirer B et C aux deux premiers tirages, soit (2/10) × (1/8) = 2,5 % : le succès est rare aussi. On attend donc un optimum à une température intermédiaire.

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage                     | Succès / tentatives (total des 3 graines) | Taux  |
|-----------------------------|-------------------------------------------|-------|
|Uniforme	                    |19 / 900	                                  |2,11 % |
|Glouton par densité (T = 0)	|0 / 900	                                  |0,00 % |
|T = 0,05	                    |341 / 900	                                |37,89 %|
|T = 0,15	                    |503 / 900	                                |55,89 %|
|T = 0,30	                    |390 / 900	                                |43,33 %|
|T = 0,70	                    |121 / 900	                                |13,44 %|
|T = 2	                      |42 / 900	                                  |4,67 % |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](courbe_temperature.png)

**Meilleur réglage essayé :**T = 0,15 (55,89 %), contre 2,11 % en uniforme et 0 % en glouton.

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

Le succès exige que les deux premiers choix soient B et C. Le premier choix est le point critique : A (score normalisé 1) est un piège, B et C (0,941) sont les bons choix, les D (0) sont inutiles. À T = 0,15, les poids sont A : 1, B et C : environ 0,675 chacun, chaque D : environ 0,001. La probabilité de tirer B ou C en premier est donc d'environ 1,35 / 2,36 ≈ 57 %. Au deuxième tirage, A n'est plus admissible (4 + 3 > 6) : les candidats sont l'autre objet (B ou C) et les D, et le softmax recalibré donne plus de 98 % à l'objet restant. Le produit vaut environ 56 %, ce qui correspond à la mesure (55,89 %). Si T est plus petit (0,05), A est trop favorisé au premier tirage (environ 38 % de succès) ; si T est plus grand (0,70 ou 2), les D polluent les deux tirages et l'on tend vers l'uniforme.

## 4. Approfondissement (facultatif)

Non traité.

Tableau ou fichier CSV de référence : Non traité

1. Deux cibles sur la même instance : Non traité
2. Les trois tailles à fraction d'optimum fixée : Non traité
3. Comparaison des deux familles : Non traité
4. Effet de la taille, conclusion : Non traité
5. Comment interpréter un taux mesuré de 0 % : Non traité

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

Le tirage softmax avec température (calcul des probabilités puis tirage par cumul avec un seul u) est directement réutilisable pour choisir le prochain token d'un modèle de langage, T réglant le compromis entre choix quasi déterministe et diversité. Les scores proviendraient alors du modèle lui-même (les logits de la dernière couche, un par token du vocabulaire) au lieu d'être calculés à la main à partir des poids et des valeurs.

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

Sur compromis_10, le softmax avec une température intermédiaire est la meilleure stratégie : T = 0,15 atteint 55,89 % de succès par tentative, contre 2,11 % pour l'uniforme et 0 % pour le glouton par densité. Avec un budget de 300 tentatives, une telle probabilité rend le succès quasi certain, alors que l'uniforme (2,11 %) est incertain et que le glouton échoue à coup sûr. Le glouton n'est pas toujours mauvais : sur qualite_6 le glouton par densité réussit 900/900 tandis que le glouton par valeur échoue 0/900, donc le choix de la qualité compte autant que la température. Le glouton est efficace quand le meilleur score mène à une solution ; le softmax est préférable quand le meilleur score est un piège, car il garde une chance de choisir les bons objets (sur compromis_10, T = 0,05 donne 37,89 % et T = 0,70 donne 13,44 %, donc un réglage trop froid ou trop chaud dégrade le résultat).

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| Nous 5  | Claude | Comprendre : explication des bibliothèques utilisées et de leur rôle.. Vérifier les calcul fait à la main | algo.py

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. les bibliotheque : mat, json, random est utilisé dans python , c'est quoi son utilisation 
2. Mes réponses sur la main est il vrai

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Section 0 (bibliothèques)  |Explication de `json`, `math`, `random`| … | … |
| Section 2 (Vérification)   |Mes réponses sur la main est il vrai | … | … |

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

Nous avons comparé chaque mesure à une prédiction faite à la main : 2/3 pour cours_3 (mesuré 66,11 %), 5/6 pour qualite_6 (mesuré 83,44 %), calcul de P(A) = 0,5350 à T = 0,10 (fréquence observée 0,5323 sur 100 000 tirages) et environ 56 % pour T = 0,15 sur compromis_10 (mesuré 55,89 %). Erreur ou limite repérée dans une réponse d'IA : … (à compléter, ou indiquer qu'il n'y en a pas eu).

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
|ANDRIANANTENAINA Havotra Herilanto	| algo.py : charger_instance, valider, tentative. Partie 1 : questions 1 à 3 (calculs à la main sur cours_3, prédiction 2/3).|
|BELAHY China Jeudidiah	|Gestion du dépôt GitHub (structure, commits, rendu du lien dans le formulaire). main.py : partie1, solveur_budget et réponse sur le INCONNU. Section 0 (reproduction des résultats).|
|RANDRIANIAINA Falimanana Lucien | algo.py : qualites, normaliser, proba, choisir (softmax et tirage par cumul). Partie 2 : questions 4 et 5 (calcul à la main à T = 0,10). |
|RAVELONARIVO Toky Irina	| main.py : question5, question6. Partie 2 : vérification du tirage pondéré (100 000 tirages) et comparaison des gloutons sur qualite_6.|
|RAZAFINDRAKOTO Alexandre Donald	| main.py : partie3 (CSV resultats_compromis10.csv, courbe courbe_temperature.png).  Partie 3 : questions 7 et 8, analyse du meilleur réglage T = 0,15. Sections 5 et 6 (lien avec l'IA, conclusion).|

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

Aucun

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre                           | Date      |
|----------------------------------|-----------|
|ANDRIANANTENAINA Havotra Herilanto| 02/12/2026|
|BELAHY China Jeudidiah	           |02/12/2026 |
|RANDRIANIAINA Falimanana Lucien   |02/12/2026 |
|RAVELONARIVO Toky Irina           |02/12/2026 |
|RAZAFINDRAKOTO Alexandre Donald   |02/12/2026 |
