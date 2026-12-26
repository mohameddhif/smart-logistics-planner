G = 2026  (PROVISOIRE : à remplacer par la graine du groupe)

# Smart Logistics Planner, Partie 1 : le plan de l'entrepôt

Projet de Problem Solving & Algorithm Engineering (ESPRIT, 1C IA).
Ce dépôt couvre les questions 1 à 5.

![Entrepôt généré avec G = 2026](docs/entrepot_2026.png)

## Lancer
    pip install matplotlib
    python3 test_partie1.py      # tests
    python3 comparaison_q4.py    # BFS / DFS (question 4)
    python3 -c "from entrepot import construire; construire(2026).afficher()"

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

## Graine
G = (somme des numéros d'inscription Esprit, chiffres seuls) mod 10000.
Chaque groupe a donc son propre entrepôt : remplacez 2026 par votre G.

Pour changer de graine :
1. mettre le nouveau G dans `comparaison_q4.py` et `diagonales.py` ;
2. redessiner l'entrepôt (ici pour G = 1234) :
   `python3 -c "from entrepot import construire; construire(1234).afficher(fichier='docs/entrepot_1234.png')"` ;
3. lancer `python3 comparaison_q4.py` et reporter les chiffres dans `docs/explications.md`
   (avec k, le nombre de passages et la figure BFS / DFS) ;
4. mettre à jour la première ligne et l'image de ce README.
