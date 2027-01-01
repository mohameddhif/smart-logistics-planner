"""Tests du bonus : python -m partie5_bonus.test_bonus (depuis la racine)"""
import random
from itertools import permutations

from graine import G
from partie5_bonus.branch_and_bound import (M_B2, branch_and_bound, cout_tournee,
                                            held_karp, plus_proche_voisin)
from partie5_bonus.mesures import matrice_aleatoire


def force_brute(M):
    return min(cout_tournee((0,) + p, M) for p in permutations(range(1, len(M))))


def test_exemple_b2_du_sujet():
    assert plus_proche_voisin(M_B2) == [0, 4, 1, 2, 3]
    assert cout_tournee([0, 4, 1, 2, 3], M_B2) == 38
    assert branch_and_bound(M_B2)[0] == 32
    cout, _, etats = held_karp(M_B2)
    assert cout == 32 and etats == 32


def test_toutes_les_methodes_trouvent_l_optimum():
    rng = random.Random(G)
    for n in (2, 3, 4, 5, 6, 7, 8):
        for _ in range(5):
            M = matrice_aleatoire(n, rng)
            attendu = force_brute(M)
            resultats = [held_karp(M)] + [branch_and_bound(M, fine, depart)
                                          for fine in (False, True) for depart in (False, True)]
            for cout, tournee, _ in resultats:
                assert cout == attendu == cout_tournee(tournee, M)
                assert tournee[0] == 0 and sorted(tournee) == list(range(n))


def test_matrice_non_symetrique():
    # La matrice du robot n'est pas symétrique : les méthodes doivent marcher aussi
    rng = random.Random(G)
    for _ in range(10):
        M = [[0 if i == j else rng.randint(1, 50) for j in range(7)] for i in range(7)]
        attendu = force_brute(M)
        assert held_karp(M)[0] == attendu
        assert branch_and_bound(M)[0] == branch_and_bound(M, borne_fine=True)[0] == attendu


def test_nombre_d_etats_de_held_karp():
    rng = random.Random(G)
    for n in (4, 6, 8, 10):
        assert held_karp(matrice_aleatoire(n, rng))[2] == (n - 1) * 2 ** (n - 2)


def test_limite_de_temps():
    try:
        branch_and_bound(matrice_aleatoire(14, random.Random(G)), limite=0.01)
    except TimeoutError:
        return
    assert False, "la limite de temps n'a pas arrêté la recherche"


if __name__ == "__main__":
    for nom, test in list(globals().items()):
        if nom.startswith("test_"):
            test()
            print("OK ", nom)
