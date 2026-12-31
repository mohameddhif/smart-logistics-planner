# Partie 2 : le robot en route (questions 6 à 11, 24 points)

Questions 6 à 10 : membre 2. Question 11 : membre 1.

## À écrire (noms imposés par le sujet)
| Question | Fonction |
|---|---|
| 6 | `bfs(entrepot, depart, arrivee)` avec la `File` |
| 7 | `dfs(entrepot, depart, arrivee)` avec la `Pile` |
| 8 | `cout_uniforme(entrepot, depart, arrivee)` |
| 9 | `a_star(entrepot, depart, arrivee, h, w=1)` et `h_nulle`, `h_manhattan`, `h_euclide`, `h_tchebychev` |
| 10 | `glouton(entrepot, depart, arrivee, h)`, puis A* pondéré (w = 2) |
| 11 | tableau comparatif sur les trajets T1 (0 → 1) et T2 (9 → 11), avec les dessins |

Chaque recherche renvoie `(chemin, cout, nb_explores)`.

`partie1/comparaison_q4.py` contient des versions simples de `bfs` et `dfs` qui ne renvoient que le
chemin : écrivez les vôtres ici.

## Cases explorées (convention entre les membres 1 et 2)
La signature imposée renvoie seulement le **nombre** de cases explorées, mais la question 11 demande de
les **dessiner**. Chaque recherche (BFS, DFS, coût uniforme, A*, glouton) accepte donc en plus un
argument facultatif `explores=None`. Si on passe une liste, la fonction y ajoute chaque case retirée de
la frontière, dans l'ordre :

    explores = []
    chemin, cout, nb_explores = bfs(entrepot, depart, arrivee, explores=explores)
    assert len(explores) == nb_explores
    entrepot.afficher(chemins=[chemin], explores=explores)

Sans cet argument, l'appel reste exactement celui du sujet.

## Ce que vous utilisez
    from graine import G
    from partie1.entrepot import POINTS, construire
    from partie1.pile_file import File, Pile

`entrepot.voisins(case)`, `entrepot.cout(case)` et `entrepot.afficher(chemins, explores)`.

## Jeu d'essai B1 (mini-entrepôt 3 × 5, sans mur)
    from partie1.entrepot import Entrepot

    e = Entrepot(3, 5, 0)
    e.passages = {frozenset((a, b)) for a in e.cases() for b in e.adjacentes(a)}
    e.encombrees = {(1, 1), (1, 2), (1, 3)} | {(2, c) for c in range(5)}
    e.glissantes = set()

De (1, 0) à (1, 4) : BFS et glouton trouvent 4 pas pour un coût de 10 ; coût uniforme et A* trouvent
6 pas pour un coût de 6.
