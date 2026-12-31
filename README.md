G = 2026  (PROVISOIRE : à remplacer par la graine du groupe)

# Smart Logistics Planner

Projet de Problem Solving & Algorithm Engineering (ESPRIT, 1C IA).
Un entrepôt, un robot, une journée de travail.

![Entrepôt généré avec G = 2026](partie1/docs/entrepot_2026.png)

## Les parties

| Dossier | Sujet | Questions | Points | État |
|---|---|---|---|---|
| [`partie1/`](partie1/) | Le plan de l'entrepôt | 1 à 5 | 14 | fait |
| [`partie2/`](partie2/) | Le robot en route | 6 à 11 | 24 | à faire |
| [`partie3/`](partie3/) | La grande tournée | 12 à 18 | 30 | à faire |
| [`partie4/`](partie4/) | Le rayonnage | 19 à 23 | 22 | à faire |
| [`partie5_bonus/`](partie5_bonus/) | Branch and Bound | 24 | +5 | à faire |

## Répartition entre les membres

| Membre | Nom | Questions | Points | Où écrire |
|---|---|---|---|---|
| 1 (intégrateur) | à compléter | 1 à 5, 11 | 20 | `partie1/`, `partie2/tableau_q11.py` |
| 2 | à compléter | 6 à 10 | 18 | `partie2/` |
| 3 | à compléter | 12 à 16 | 19 | `partie3/` |
| 4 | à compléter | 17, 18, 23, 24 | 20 | `partie3/genetique.py`, `partie3/verdict_q18.py`, `partie4/camera_q23.py`, `partie5_bonus/` |
| 5 | à compléter | 19 à 22 | 18 | `partie4/` |

Les 10 points de qualité (tests, commentaires, README, journal d'expériences) sont à la charge de
chacun pour son propre code. L'intégrateur vérifie que les parties s'enchaînent.

**Ordre de travail :** le membre 2 commence en premier (A* sert aux questions 11 et 12) ; les membres
3 et 5 peuvent commencer tout de suite (le membre 3 avec la matrice B2) ; les questions 11, 18, 23
et 24 viennent en dernier.

À la soutenance, chacun peut être interrogé sur n'importe quelle partie : lisez le code des autres.

## Ce qui est partagé

| Fichier | Écrit par | Utilisé par |
|---|---|---|
| `graine.py` (G) | tout le groupe | toutes les parties |
| `partie1/entrepot.py` | partie 1 | parties 2 et 3 |
| `partie1/pile_file.py` | partie 1 | partie 2 |
| `partie2/` : les méthodes de recherche | membre 2 | question 11 (membre 1) |
| `partie2/` : `a_star`, `h_manhattan` | membre 2 | question 12 (membre 3) |
| `partie3/` : matrice, tournées, `held_karp`, recuit | membre 3 | questions 17, 18 et 24 (membre 4) |
| `partie4/` : `CSP`, `backtracking`, `ac3` | membre 5 | question 23 (membre 4) |
| `README.md`, `.gitignore` | tout le groupe | tout le groupe |

La partie 4 ne dépend d'aucune autre partie.

On importe le code d'une autre partie, on ne le copie pas :

    from graine import G
    from partie1.entrepot import POINTS, construire

## Lancer

Toutes les commandes se lancent depuis la racine du dépôt (le dossier de ce README) :

    pip install matplotlib
    python3 -m partie1.test_partie1

## Travailler à cinq

- Chacun modifie ses propres fichiers (colonne « Où écrire »). Pour un autre fichier, demandez à son auteur.
- Ne renommez pas une fonction utilisée par une autre partie sans prévenir.
- `git pull` avant de commencer, puis de petits commits.

## Graine

G = (somme des numéros d'inscription Esprit, chiffres seuls) mod 10000.

Pour la changer : modifier `graine.py` et la première ligne de ce README, puis régénérer les
résultats (voir [`partie1/README.md`](partie1/README.md)).
