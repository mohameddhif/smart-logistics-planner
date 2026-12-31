G = 2026  (PROVISOIRE : à remplacer par la graine du groupe)

# Smart Logistics Planner

Projet de Problem Solving & Algorithm Engineering (ESPRIT, 1C IA).
Un entrepôt, un robot, une journée de travail.

![Entrepôt généré avec G = 2026](partie1/docs/entrepot_2026.png)

## Répartition

| Dossier | Sujet | Questions | Points | Membre | État |
|---|---|---|---|---|---|
| [`partie1/`](partie1/) | Le plan de l'entrepôt | 1 à 5 | 14 | à compléter | fait |
| [`partie2/`](partie2/) | Le robot en route | 6 à 11 | 24 | à compléter | à faire |
| [`partie3/`](partie3/) | La grande tournée | 12 à 18 | 30 | à compléter | à faire |
| [`partie4/`](partie4/) | Le rayonnage | 19 à 23 | 22 | à compléter | à faire |
| [`partie5_bonus/`](partie5_bonus/) | Branch and Bound | 24 | +5 | à compléter | à faire |

À la soutenance, chacun peut être interrogé sur n'importe quelle partie : lisez le code des autres.

## Ce qui est partagé

| Fichier | Écrit par | Utilisé par |
|---|---|---|
| `graine.py` (G) | tout le groupe | toutes les parties |
| `partie1/entrepot.py` | partie 1 | parties 2 et 3 |
| `partie1/pile_file.py` | partie 1 | partie 2 |
| `partie2/` : `a_star`, `h_manhattan` | partie 2 | partie 3 |
| `partie3/` : `plus_proche_voisin`, `held_karp` | partie 3 | partie 5 |
| `README.md`, `.gitignore` | tout le groupe | tout le groupe |

La partie 4 ne dépend d'aucune autre.

On importe le code d'une autre partie, on ne le copie pas :

    from graine import G
    from partie1.entrepot import POINTS, construire

## Lancer

Toutes les commandes se lancent depuis la racine du dépôt (le dossier de ce README) :

    pip install matplotlib
    python3 -m partie1.test_partie1

## Travailler à cinq

- Chacun modifie son dossier. Pour un fichier d'une autre partie, demandez à son auteur.
- Ne renommez pas une fonction utilisée par une autre partie sans prévenir.
- `git pull` avant de commencer, puis de petits commits.

## Graine

G = (somme des numéros d'inscription Esprit, chiffres seuls) mod 10000.

Pour la changer : modifier `graine.py` et la première ligne de ce README, puis régénérer les
résultats (voir [`partie1/README.md`](partie1/README.md)).
