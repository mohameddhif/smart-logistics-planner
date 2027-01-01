# Partie 4 : Résolution du problème de rangement (CSP)

## Présentation

Cette partie consiste à modéliser et résoudre un problème de rangement de palettes dans un entrepôt en utilisant les techniques de **Constraint Satisfaction Problems (CSP)**.

L'objectif est d'attribuer une position à chaque palette tout en respectant l'ensemble des contraintes définies dans l'énoncé.

## Objectifs

- Modéliser le problème sous forme de CSP.
- Implémenter une résolution par Backtracking.
- Améliorer la recherche avec les heuristiques MRV et Degree.
- Utiliser le Forward Checking pour réduire les domaines.
- Implémenter l'algorithme AC-3 pour assurer la cohérence des arcs.
- Étudier l'impact des contraintes supplémentaires liées aux caméras.

## Structure des fichiers

| Fichier | Description |
|---|---|
| `csp.py` | Implémentation du modèle CSP et des algorithmes de résolution. |
| `test_partie4.py` | Tests permettant de vérifier le fonctionnement des algorithmes. |
| `explications.md` | Explication détaillée de la modélisation et des méthodes utilisées. |
| `mesures.py` | Exécution des expériences et comparaison des performances. |

## Questions traitées

### Question 19 : Modélisation du CSP
Définition des variables, des domaines et des contraintes du problème. Implémentation d'une classe CSP générique.

### Question 20 : Backtracking
Résolution du problème par recherche exhaustive avec un ordre fixe des variables et des valeurs. Comptage des nœuds visités et des retours en arrière.

### Question 21 : Optimisation de la recherche
Amélioration du Backtracking à l'aide de :
- MRV (Minimum Remaining Values).
- Degree Heuristic.
- Forward Checking.

### Question 22 : Algorithme AC-3
Application de l'algorithme AC-3 pour réduire les domaines des variables avant la recherche et améliorer l'efficacité de la résolution.

### Question 23 : Contraintes des caméras
Ajout de contraintes supplémentaires liées à la surveillance de certaines positions, puis étude de leur impact sur la cohérence des domaines et la recherche de solutions.

## Exécution

Depuis la racine du projet, les commandes suivantes permettent d'exécuter les tests et les mesures :

```bash
python -m unittest partie4.test_partie4
python partie4/mesures.py
```

## Conclusion

Cette partie met en pratique les principales techniques de résolution des CSP, depuis la modélisation du problème jusqu'à l'optimisation de la recherche. Elle permet également de comparer différentes stratégies et d'étudier l'effet de contraintes supplémentaires sur la recherche de solutions.
