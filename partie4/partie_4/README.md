# Partie 4 — Le rayonnage (Q19 à Q23)

Cette partie est autonome : elle n'importe aucun module des parties 1, 2 ou 3.

## Fichiers
- `csp.py` : classe CSP, modélisation, backtracking, MRV/degré, forward checking, AC-3 et caméra.
- `test_partie4.py` : tests automatiques des règles et des variantes.

## Lancement depuis la racine du dépôt
```bash
python -m partie4.csp
python -m partie4.test_partie4
```

## Modélisation
Variables dans l'ordre imposé : `FR, UR, CH, LO, FG, EL, VR`.
Les domaines unaires appliquent les règles 2, 3, 4, 6 et 7. La règle « tous différents » est encodée par une contrainte binaire `!=` entre chaque paire de palettes. Les règles 5, 8, 9, 10 et 11 sont également des contraintes binaires.

## Conventions de mesure
- `nodes` : appels récursifs de backtracking, appel initial compris.
- `backtracks` : nœuds non terminaux qui ne produisent aucune solution.
- Les valeurs sont essayées dans l'ordre croissant. MRV choisit le plus petit domaine restant ; en cas d'égalité, le degré choisit la variable ayant le plus de voisins non affectés ; le dernier départage suit l'ordre initial.
- Forward checking retire les valeurs incompatibles des domaines des voisins après chaque affectation.
- AC-3 modifie les domaines du CSP fourni et renvoie `False` si un domaine devient vide.

Les temps sont mesurés localement et peuvent varier selon l'ordinateur. Le nombre de solutions doit rester identique pour toutes les variantes de Q21.
