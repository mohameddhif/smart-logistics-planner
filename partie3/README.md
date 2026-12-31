# Partie 3 : la grande tournée (questions 12 à 18, 30 points)

Questions 12 à 16 : membre 3. Questions 17 et 18 : membre 4.

## À écrire (noms imposés par le sujet)
| Question | Fonction |
|---|---|
| 12 | `matrice_couts(entrepot, points)` : matrice des coûts A* (Manhattan) |
| 13 | `cout_tournee(tournee, M)`, `plus_proche_voisin(M)` |
| 14 | `held_karp(M)`, qui renvoie `(cout_optimal, tournee_optimale)` |
| 15 | `descente_2opt(tournee, M)` |
| 16 | `recuit_simule(M, T0, alpha, n_palier, voisinage, rng, T_fin=0.5)`, `voisin_echange`, `voisin_2opt` |
| 17 | `algo_genetique(M, taille_pop, n_gen, p_mut, k_tournoi, n_elite, rng)` |
| 18 | comparaison sur les instances de 12 et 30 points |

Une tournée est une liste d'indices qui commence par 0 (le quai), sans répéter 0 à la fin ; son coût
inclut le retour.

## Ce que vous utilisez
    from graine import G
    from partie1.entrepot import POINTS, construire

et `a_star`, `h_manhattan` de la partie 2. En attendant qu'elle soit prête, testez avec la matrice B2.

## Jeux d'essai
- **B2** (matrice de 5 points, ci-dessous) : plus proche voisin = 38 (0, 4, 1, 2, 3) ; Held-Karp = 32,
  avec 32 états ; la descente 2-opt depuis `[0, 1, 2, 3, 4]` (coût 33) arrive à 32.
- **B3** (Metropolis) : (T, ΔE) → P : (100, 5) → 0,951 ; (10, 5) → 0,607 ; (2, 6) → 0,050 ; (1, 5) → 0,0067.
- **B4** (croisement OX) : retrouver exactement l'exemple de l'annexe A du sujet.

Matrice B2 :

    M = [[0, 12, 10, 19, 8],
         [12, 0, 3, 7, 2],
         [10, 3, 0, 6, 20],
         [19, 7, 6, 0, 4],
         [8, 2, 20, 4, 0]]
