# Préparer la soutenance

## Questions probables
- **Pourquoi une pile pour générer ?** Elle garde le chemin parcouru, ce qui permet de revenir en arrière.
- **Que se passe-t-il avec une file à la place ?** On explore en largeur : le labyrinthe a des couloirs beaucoup plus courts.
- **Pourquoi `frozenset` pour un passage ?** (a, b) et (b, a) désignent le même passage, et un frozenset peut aller dans un ensemble.
- **Pourquoi `random.Random(G)` et pas `random.seed` ?** Le générateur est local : les résultats sont reproductibles sans effet sur le reste du programme.
- **Pourquoi la liste des murs est-elle ordonnée ?** Pour que le tirage donne le même résultat à chaque exécution.

## Modifications en direct
| Demande | Où modifier dans `partie1/entrepot.py` |
|---|---|
| Changer un coût | `COUT_ALLEE`, `COUT_GLISSANT`, `COUT_ENCOMBRE` |
| Élargir la zone encombrée | `RAYON_ENCOMBRE` |
| Ajouter un centre encombré | `CENTRES_ENCOMBRES` |
| Plus de sol glissant | `TAUX_GLISSANT` |
| Plus de boucles | l'argument de `ouvrir_passages` dans `construire` |
| Diagonales | voir `diagonales.py` |

Après un changement de coût, de rayon ou de centres, `test_couts` et `test_regles_de_cout` peuvent
échouer : c'est normal, ils vérifient les règles du sujet.

## Diagonales et heuristiques (partie 2)
Avec des diagonales au même coût qu'un pas, Manhattan peut surestimer le coût restant : elle n'est
plus admissible. Tchebychev le reste.
