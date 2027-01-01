# Partie 4 : le rayonnage (questions 19 à 22)

Pour refaire les mesures : `python -m partie4.mesures`. Pour les tests : `python -m partie4.test_partie4`.
Les temps changent d'un ordinateur à l'autre. Les nombres de solutions, de nœuds et de retours ne changent pas.
Cette partie n'utilise aucun hasard, donc pas la graine G.

## Question 19 : modéliser

- **Variables** : les 7 palettes.
- **Domaines** : les emplacements possibles. Les règles 2, 3, 4, 6 et 7 concernent une seule palette, donc elles réduisent directement son domaine.
- **Contraintes entre deux palettes** : la règle 1 donne 21 contraintes (une par paire de palettes). Les règles 5, 8, 9, 10 et 11 en donnent 5 autres.

Nombre de rangements à tester par force brute :

- (a) sans la règle 1 : 9⁷ = **4 782 969** (9 choix pour chaque palette) ;
- (b) avec la règle 1 : 9 × 8 × 7 × 6 × 5 × 4 × 3 = **181 440**.

## Question 20 : retour arrière simple

On place une palette, on passe à la suivante, et on revient en arrière quand rien ne convient.
Il y a **239 solutions**. La force brute sur les 181 440 rangements en trouve aussi 239.

Comment nous comptons :

- **nœud** : un appel récursif, y compris le premier (vide) et ceux des solutions ;
- **retour arrière** : une palette choisie n'a aucune valeur qui permette de continuer.

## Question 21 : choisir intelligemment

Recherche de toutes les solutions (temps médian sur 100 essais) :

| Variante | Solutions | Nœuds visités | Retours arrière | Temps (ms) |
|---|---|---|---|---|
| Backtracking simple | 239 | 573 | 46 | 4,84 |
| + MRV et degré | 239 | 422 | 0 | 7,80 |
| + forward checking | 239 | 522 | 0 | 6,54 |
| + MRV, degré et forward checking | 239 | 422 | 0 | 10,73 |
| AC-3 puis MRV, degré et forward checking | 239 | 422 | 0 | 9,15 |

**Analyse.**

- **En nombre de nœuds**, les trois variantes avec MRV sont les meilleures (422). MRV place d'abord la palette la plus difficile, donc les échecs arrivent tôt.
- **En temps**, la version simple est la plus rapide dans cette mesure (4,84 ms). MRV doit compter les choix de chaque palette à chaque étape : ce calcul coûte plus que ce qu'il fait gagner sur un problème aussi petit.
- **Prudence avec les temps** : ils sont très courts et varient d'une mesure à l'autre. Sur un autre ordinateur, le forward checking seul était le plus rapide (2,66 ms, contre 4,47 ms pour la version simple). Le classement fiable est celui des nœuds, qui ne change jamais.
- **AC-3 n'enlève aucun nœud ici** : MRV et le forward checking évitent déjà toutes les impasses.
- Il reste beaucoup de nœuds dans tous les cas, car il faut bien construire les 239 solutions.

## Question 22 : AC-3

Pour chaque valeur d'une palette, AC-3 demande : « existe-t-il une valeur compatible chez l'autre palette ? » Sinon, il retire la valeur.

| Palette | Avant | Après | Valeurs retirées |
|---|---|---|---|
| FR | 1 à 3 | 1 à 3 | 0 |
| UR | 1 à 3 | 1 à 3 | 0 |
| CH | 5 à 9 | **6 à 9** | 1 |
| LO | 1 à 4 | 1 à 4 | 0 |
| FG | 2 à 9 | 2 à 9 | 0 |
| EL | 1 à 9 | **1 à 5** | 4 |
| VR | 1 à 9 | 1 à 9 | 0 |

- **Pourquoi CH perd 5** : il faut |CH − FR| ≥ 5. Avec CH = 5 et FR = 1, 2 ou 3, l'écart vaut 4, 3 ou 2. Aucun ne suffit.
- **Pourquoi EL perd 6, 7, 8 et 9** : il faut |EL − UR| ≤ 2 et UR vaut au plus 3. Donc EL vaut au plus 3 + 2 = 5.

## Préparer l'oral

**Expliquer `backtracking` en quatre phrases.** Je choisis une palette libre. J'essaie ses emplacements compatibles un par un. Pour chacun, je relance la même fonction sur les palettes restantes. Au retour, j'efface mon choix et j'essaie le suivant.

**Ajouter une règle en direct.** Tout se passe dans `csp_rayonnage`, dans `csp.py` :

- règle entre deux palettes, par exemple « le fragile et le vrac ne sont pas côte à côte » : ajouter dans la liste `contraintes`
  `("FG", "VR", lambda fg, vr: abs(fg - vr) >= 2),`
  → il reste 131 solutions ;
- règle sur une palette, par exemple « le vrac n'est pas à l'emplacement 9 » : ajouter juste avant `return csp`
  `csp.reduire("VR", lambda e: e != 9)`
  → il reste 207 solutions.

**Questions probables**

- *Différence entre forward checking et AC-3 ?* Le forward checking agit après chaque placement et regarde seulement les voisines de la palette placée. AC-3 peut agir avant tout placement et recommence tant qu'un domaine change.
- *Pourquoi le nombre de solutions ne change-t-il pas entre les variantes ?* Elles changent l'ordre de recherche ou retirent des valeurs impossibles. Elles ne retirent jamais une solution.
