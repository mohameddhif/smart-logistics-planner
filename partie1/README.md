# Partie 1 : le plan de l'entrepôt (questions 1 à 5)

Questions 1 à 5 : membre 1.

## Lancer (depuis la racine du dépôt)
    python3 -m partie1.test_partie1      # tests
    python3 -m partie1.comparaison_q4    # BFS / DFS (question 4)
    python3 -m partie1.diagonales        # exemple de modification en direct
    python3 -c "from graine import G; from partie1.entrepot import construire; construire(G).afficher()"

## Fichiers
| Fichier | Contenu |
|---|---|
| `pile_file.py` | Q1 et Q2 : Pile, File à deux piles |
| `entrepot.py` | Q3 à Q5 : génération, passages, coûts, affichage |
| `comparaison_q4.py` | Q4 : comparaison BFS / DFS |
| `diagonales.py` | exemple de modification en direct |
| `test_partie1.py` | tests |

## Documentation
- [Explications et analyses](docs/explications.md)
- [Préparer la soutenance](docs/soutenance.md)

## Après un changement de graine
1. redessiner l'entrepôt (ici pour G = 1234) :
   `python3 -c "from partie1.entrepot import construire; construire(1234).afficher(fichier='partie1/docs/entrepot_1234.png')"` ;
2. lancer `python3 -m partie1.comparaison_q4` et reporter les chiffres dans `docs/explications.md`
   (avec k, le nombre de passages et la figure BFS / DFS) ;
3. mettre à jour l'image du README à la racine.
