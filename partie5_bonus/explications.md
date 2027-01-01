# Bonus : Branch and Bound contre Held-Karp (question 24)

Depuis la racine du dépôt :

    python -m partie5_bonus.branch_and_bound
    python -m partie5_bonus.test_bonus
    python -m partie5_bonus.mesures

Le problème : partir du quai (0), visiter chaque zone une fois et revenir, pour le coût le plus bas.
Les deux méthodes sont **exactes** : elles trouvent toujours la meilleure tournée.

Ce dossier contient ses propres versions de `plus_proche_voisin` et `held_karp`, pour pouvoir être
testé sans attendre la partie 3.

## a. Comment marche Branch and Bound

On construit la tournée zone par zone. Si le coût déjà payé est supérieur ou égal à celui de la
meilleure tournée connue, on abandonne cette branche (**élagage**) : continuer ne peut pas la rendre
moins chère, car les coûts ne sont jamais négatifs.

Exemple B2 du sujet : le plus proche voisin donne 38. Les deux méthodes exactes trouvent 32.

## b. Mesures

Matrices aléatoires symétriques (coûts de 1 à 100), générateur initialisé avec G + n. Médiane sur
5 matrices par taille. « Pire » est la matrice la plus lente. Les temps dépendent de l'ordinateur ;
les nombres de nœuds et d'états n'en dépendent pas, mais les nœuds changent avec G.

| n | B&B (s) | B&B pire (s) | B&B nœuds | Borne fine (s) | Borne fine nœuds | Held-Karp (s) | États |
|---|---|---|---|---|---|---|---|
| 4 | 0,0000 | 0,0001 | 16 | 0,0000 | 13 | 0,0000 | 12 |
| 6 | 0,0001 | 0,0002 | 271 | 0,0001 | 175 | 0,0001 | 80 |
| 8 | 0,0009 | 0,0023 | 1 725 | 0,0005 | 776 | 0,0007 | 448 |
| 10 | 0,0258 | 0,0569 | 47 581 | 0,0100 | 17 787 | 0,0053 | 2 304 |
| 12 | 0,4118 | 0,6540 | 675 378 | 0,0650 | 115 651 | 0,0307 | 11 264 |
| 14 | 2,0982 | 6,6898 | 4 088 759 | 0,2337 | 455 368 | 0,2167 | 53 248 |

Aucune exécution n'a dépassé 60 s. Held-Karp seul :

| n | Temps (s) | États |
|---|---|---|
| 15 | 0,65 | 114 688 |
| 16 | 1,25 | 245 760 |
| 17 | 4,14 | 524 288 |
| 18 | 10,07 | 1 114 112 |

![Courbes de temps](courbes_bonus.png)

## c. Mémoire de Held-Karp

Un état est un couple (zones visitées S, dernière zone j). Il y a n − 1 choix pour j. Chacune des
n − 2 autres zones est dans S ou non, donc 2ⁿ⁻² possibilités. Total : **(n − 1) · 2ⁿ⁻²**. Le nombre
mesuré est exactement celui de la formule. Pour n = 18, le programme a utilisé environ 280 Mo.

## Analyse

- **Mur du temps : Branch and Bound.** Il garde seulement la tournée en cours, donc très peu de
  mémoire, mais son nombre de nœuds peut approcher (n − 1)! dans le pire cas. De n = 12 à n = 14, il
  est multiplié par 6 environ. Son temps varie aussi beaucoup d'une matrice à l'autre.
- **Mur de la mémoire : Held-Karp.** Il garde tous les états. Leur nombre fait plus que doubler à
  chaque zone ajoutée. Pour n = 30, il y en aurait environ 7,8 milliards.
- **Pourquoi un bon départ ?** Plus la meilleure tournée connue est bonne, plus on coupe tôt. Dans nos
  mesures, le gain est réel mais modeste, de 7 à 15 % de nœuds en moins, car la recherche trouve vite
  une bonne tournée elle-même :

| n | Départ à l'infini | Départ avec le plus proche voisin |
|---|---|---|
| 8 | 1 894 | 1 725 |
| 10 | 56 006 | 47 581 |
| 12 | 728 692 | 675 378 |

- **Borne plus fine.** Il faudra encore quitter la zone actuelle et chaque zone non visitée. On ajoute
  donc au coût partiel le trajet le moins cher qui sort de chacune. Cette estimation ne dépasse jamais
  le vrai coût restant, donc on ne coupe jamais la meilleure tournée. Pour n = 14, elle divise le
  nombre de nœuds par 9 environ (`borne_fine=True`).
