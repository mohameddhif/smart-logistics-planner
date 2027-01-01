# Partie 4 — Analyse et résultats (Q19 à Q23)

## Q19 — Modélisation

Les variables sont `FR`, `UR`, `CH`, `LO`, `FG`, `EL`, `VR`. Une valeur est un emplacement parmi 1 et 9.

| Variable | Domaine initial | Justification |
|---|---|---|
| FR | {1, 2, 3} | produits frais près de la chambre froide |
| UR | {1, 2, 3} | commande urgente près du quai |
| CH | {5, 6, 7, 8, 9} | produits chimiques au fond |
| LO | {1, 2, 3, 4} | charge lourde côté quai |
| FG | {2, 3, 4, 5, 6, 7, 8, 9} | le fragile n'est pas en 1 |
| EL | {1, 2, 3, 4, 5, 6, 7, 8, 9} | pas de restriction unaire |
| VR | {1, 2, 3, 4, 5, 6, 7, 8, 9} | pas de restriction unaire |

La règle « tous différents » est traduite en contraintes `X != Y` pour chaque paire de palettes. Les cinq autres règles sont des contraintes binaires sur les distances.

Nombre d'affectations complètes à tester avant les autres règles :
- Sans la règle 1 : `9^7 = 4 782 969`.
- Avec la règle 1 seulement : `9 × 8 × 7 × 6 × 5 × 4 × 3 = 181 440`.

## Q20 — Backtracking simple

Avec l'ordre des variables FR, UR, CH, LO, FG, EL, VR et les valeurs croissantes, le programme trouve **239 solutions**. Une solution valide est :

`FR=1, UR=2, CH=6, LO=3, FG=7, EL=4, VR=8`.

Avec la convention du programme : 573 appels récursifs (racine comprise) et 51 nœuds sans solution.

## Q21 — Comparaison des variantes

Exemple de mesure sur l'environnement d'exécution actuel (les temps peuvent varier selon l'ordinateur) :

| Variante | Nœuds visités | Retours arrière* | Temps (ms) | Solutions |
|---|---:|---:|---:|---:|
| Backtracking simple | 573 | 51 | 16,72 | 239 |
| MRV et degré | 567 | 53 | 15,62 | 239 |
| Forward checking | 522 | 29 | 11,04 | 239 |
| MRV, degré et forward checking | 422 | 0 | 7,43 | 239 |
| AC-3 puis MRV, degré et forward checking | 422 | 0 | 13,66 | 239 |

*Convention de comptage utilisée dans le code : un retour arrière est compté lorsqu'une branche est abandonnée parce que le forward checking vide un domaine, ou lorsqu'un nœud récursif ne mène à aucune solution. Cette convention est explicitée pour rendre les chiffres reproductibles ; d'autres implémentations peuvent compter différemment.

La variante MRV + degré + forward checking visite le moins de nœuds dans cette exécution. MRV choisit d'abord la variable la plus contrainte (plus petit domaine restant) ; le degré départage les égalités en privilégiant celle qui a le plus de voisins encore non affectés. Le forward checking élimine immédiatement les valeurs devenues impossibles. AC-3 ne réduit pas davantage les domaines initiaux ici que ce qui est déjà exploité par MRV et le forward checking ; son coût supplémentaire explique que son temps ne soit pas meilleur dans cette mesure.

## Q22 — AC-3

Domaines avant AC-3 :
- FR={1,2,3}, UR={1,2,3}, CH={5,6,7,8,9}, LO={1,2,3,4}
- FG={2,3,4,5,6,7,8,9}, EL={1,2,3,4,5,6,7,8,9}, VR={1,2,3,4,5,6,7,8,9}

Domaines après AC-3 :
- FR={1,2,3}, UR={1,2,3}, CH={6,7,8,9}, LO={1,2,3,4}
- FG={2,3,4,5,6,7,8,9}, EL={1,2,3,4,5}, VR={1,2,3,4,5,6,7,8,9}

AC-3 retire donc 1 valeur du domaine de CH (5) et 4 valeurs du domaine de EL (6, 7, 8, 9). La valeur 5 de CH ne peut convenir à aucune valeur de FR : même avec FR=1, la distance vaut seulement 4, alors qu'il faut au moins 5. Pour EL, la règle `|EL-UR| <= 2` et `UR <= 3` impliquent `EL <= 5` ; les valeurs 6 à 9 n'ont donc aucun support dans le domaine de UR.

## Q23 — Contrainte de la caméra

On réduit les domaines de FR, UR et EL à `{1,2}`. AC-3 renvoie **True** : chaque valeur de chaque variable a encore un support dans le domaine de chacune de ses voisines, pris deux à deux. Pourtant, le CSP n'a aucune solution : trois variables doivent recevoir des valeurs distinctes, mais seulement deux emplacements sont disponibles. C'est le principe des tiroirs.

Le backtracking avec MRV et forward checking conclut à **0 solution** (3 appels récursifs avec l'implémentation fournie). Ce cas montre que la cohérence d'arc est une condition locale, pas une garantie de satisfaisabilité globale.

## Reproductibilité

Lancer `python -m partie4.csp` pour afficher les résultats, puis `python -m partie4.test_partie4` pour exécuter les tests. Les temps d'exécution sont propres à la machine et ne doivent pas être présentés comme des constantes théoriques.
