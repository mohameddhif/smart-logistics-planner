"""Exemple de modification en direct : autoriser les déplacements en diagonale.

Règle choisie : une diagonale est permise si un des deux trajets "en L" est libre.
"""
from graine import G
from partie1.entrepot import construire


def voisins_avec_diagonales(e, case):
    resultat = list(e.voisins(case))
    for coin in e.voisins(case):
        for v in e.voisins(coin):
            diagonale = abs(v[0] - case[0]) == 1 and abs(v[1] - case[1]) == 1
            if diagonale and v not in resultat:
                resultat.append(v)
    return resultat


if __name__ == "__main__":
    e = construire(G)
    print(voisins_avec_diagonales(e, (8, 23)))
