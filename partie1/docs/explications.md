# Explications et analyses

## La pile (Q1)
Dernier entré, premier sorti. La fin d'une liste Python sert de sommet : `append` et `pop` sont en O(1).

## La file à deux piles (Q2)
`enfiler` ajoute à la pile d'entrée. `defiler` prend au sommet de la pile de sortie. Quand la sortie
est vide, on y vide l'entrée, ce qui inverse l'ordre : le plus ancien se retrouve au sommet.

Un appel peut coûter O(n), mais chaque élément n'est transféré qu'une fois. n opérations coûtent
O(n) au total, soit O(1) amorti.

## Le labyrinthe (Q3)
Un mur est l'absence de passage entre deux cases voisines. On part d'une case au hasard. Tant que la
pile n'est pas vide, on regarde son sommet : s'il a une voisine non visitée, on abat le mur et on
l'empile, sinon on dépile (retour arrière).

384 cases toutes atteignables avec 383 passages : un graphe connexe à n sommets et n-1 arêtes est un
arbre, donc sans boucle.

## Ouvrir des passages (Q4)
k = 40 + (G mod 31) murs sont abattus, soit k = 51 pour G = 2026.

**Combien de chemins sans détour entre deux cases ?** Dans un labyrinthe parfait (un arbre) : exactement
un. Après ouverture : 434 passages pour 384 cases, soit 434 − 384 + 1 = 51 boucles indépendantes (autant
que de murs abattus). Il existe alors plusieurs chemins entre de nombreux couples de cases.

**Pourquoi est-ce indispensable pour la partie 2 ?** Avec un seul chemin possible, BFS, DFS, coût
uniforme et A* renverraient tous le même trajet : seul le nombre de cases explorées changerait.

Résultats avec G = 2026, du quai (0) à la zone A (1) :

| Version | Algorithme | Pas | Coût |
|---|---|---|---|
| parfait | BFS | 93 | 116 |
| parfait | DFS | 93 | 116 |
| ouvert | BFS | 45 | 50 |
| ouvert | DFS | 103 | 124 |

Sur le labyrinthe parfait, les deux trouvent le même chemin car il n'y en a qu'un. Sur l'entrepôt
ouvert, BFS trouve le moins de pas, DFS suit la première branche qui aboutit.

![BFS en bleu (45 pas), DFS en orange (103 pas)](q4_bfs_dfs_2026.png)

*Entrepôt ouvert : BFS en bleu (45 pas), DFS en orange (103 pas).*

## Coûts (Q5)
On paie la case dans laquelle on entre. Encombrée = 3 (22 cases), glissante = 2 (18 cases, 5 % des
352 cases ordinaires), allée = 1.
