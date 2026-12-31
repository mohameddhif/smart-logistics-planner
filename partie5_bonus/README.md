# Partie 5 (bonus) : Branch and Bound (question 24, +5 points)

Question 24 : membre 4.

## À écrire
- `branch_and_bound(M)` : élaguer dès que `cout_partiel >= meilleur_cout`, avec `meilleur_cout`
  initialisé par le plus proche voisin ;
- un benchmark sur des matrices symétriques aléatoires, n = 4, 6, 8, 10, 12, 14 (60 s au plus par
  exécution), temps et nœuds visités, contre Held-Karp ; puis Held-Karp seul jusqu'à n = 18 ;
- les courbes de temps, la mémoire de Held-Karp ((n − 1) · 2ⁿ⁻²) et une borne inférieure plus fine.

## Ce que vous utilisez
    from graine import G

et `held_karp`, `plus_proche_voisin` de la partie 3. En attendant, la matrice B2
(voir [`partie3/README.md`](../partie3/README.md)) donne un optimum de 32.
