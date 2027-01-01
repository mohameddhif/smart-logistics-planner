"""Question 24 (bonus) : Branch and Bound contre Held-Karp.

Le problème : partir du quai (0), visiter chaque zone une fois, revenir au quai,
pour le coût le plus bas. M[i][j] est le coût pour aller de i à j.

Lancer la démonstration :  python -m partie5_bonus.branch_and_bound
"""
import time
from itertools import combinations

# Matrice B2 de l'annexe du sujet : l'optimum vaut 32
M_B2 = [[0, 12, 10, 19, 8],
        [12, 0, 3, 7, 2],
        [10, 3, 0, 6, 20],
        [19, 7, 6, 0, 4],
        [8, 2, 20, 4, 0]]


def cout_tournee(tournee, M):
    """Coût total de la tournée, retour au quai compris."""
    total = 0
    for i in range(len(tournee) - 1):
        total += M[tournee[i]][tournee[i + 1]]
    return total + M[tournee[-1]][tournee[0]]


def plus_proche_voisin(M):
    """Première tournée simple : toujours aller à la zone libre la plus proche."""
    tournee = [0]
    libres = set(range(1, len(M)))
    while libres:
        ici = tournee[-1]
        suivante = min(libres, key=lambda j: (M[ici][j], j))
        tournee.append(suivante)
        libres.remove(suivante)
    return tournee


def branch_and_bound(M, borne_fine=False, bon_depart=True, limite=None):
    """Renvoie (cout_optimal, tournee_optimale, noeuds_visites).

    borne_fine : ajouter au coût partiel une estimation du coût restant.
    bon_depart : commencer avec le coût du plus proche voisin (sinon l'infini).
    limite     : temps maximal en secondes ; au-delà, lève TimeoutError.
    """
    n = len(M)
    debut = time.perf_counter()

    meilleure_tournee = plus_proche_voisin(M) if bon_depart else None
    meilleur_cout = cout_tournee(meilleure_tournee, M) if bon_depart else float("inf")
    noeuds = 0

    # Coût du trajet le moins cher qui quitte chaque zone
    sortie_min = [min((M[i][j] for j in range(n) if j != i), default=0) for i in range(n)]

    def explorer(tournee, cout_partiel, reste_min):
        nonlocal meilleur_cout, meilleure_tournee, noeuds
        noeuds += 1
        if limite and noeuds % 10000 == 0 and time.perf_counter() - debut > limite:
            raise TimeoutError

        # Élagage : cette branche ne peut plus battre la meilleure tournée
        borne = cout_partiel + reste_min if borne_fine else cout_partiel
        if borne >= meilleur_cout:
            return

        ici = tournee[-1]
        if len(tournee) == n:                      # toutes les zones sont visitées
            total = cout_partiel + M[ici][0]       # retour au quai
            if total < meilleur_cout:
                meilleur_cout = total
                meilleure_tournee = list(tournee)
            return

        for suivante in range(1, n):
            if suivante not in tournee:
                tournee.append(suivante)                               # essayer
                explorer(tournee, cout_partiel + M[ici][suivante],
                         reste_min - sortie_min[ici])                  # continuer
                tournee.pop()                                          # revenir

    explorer([0], 0, sum(sortie_min))
    return meilleur_cout, meilleure_tournee, noeuds


def held_karp(M):
    """Méthode exacte par programmation dynamique, pour comparer.
    Renvoie (cout_optimal, tournee_optimale, nombre_d_etats).

    table[(S, j)] = (coût minimal pour partir de 0, visiter S et finir en j,
                     zone visitée juste avant j)
    """
    n = len(M)
    table = {(frozenset([j]), j): (M[0][j], 0) for j in range(1, n)}
    for taille in range(2, n):
        for zones in combinations(range(1, n), taille):
            S = frozenset(zones)
            for j in zones:
                avant = S - {j}
                table[(S, j)] = min((table[(avant, i)][0] + M[i][j], i) for i in avant)

    S = frozenset(range(1, n))
    cout, j = min((table[(S, j)][0] + M[j][0], j) for j in S)

    # Remonter la table pour retrouver la tournée
    tournee = []
    while S:
        tournee.append(j)
        precedente = table[(S, j)][1]
        S = S - {j}
        j = precedente
    return cout, [0] + tournee[::-1], len(table)


def demonstration():
    depart = plus_proche_voisin(M_B2)
    print("Plus proche voisin :", depart, "coût", cout_tournee(depart, M_B2))
    cout, tournee, noeuds = branch_and_bound(M_B2)
    print("Branch and Bound   :", tournee, "coût", cout, "-", noeuds, "nœuds visités")
    cout, tournee, etats = held_karp(M_B2)
    print("Held-Karp          :", tournee, "coût", cout, "-", etats, "états en mémoire")


if __name__ == "__main__":
    demonstration()
