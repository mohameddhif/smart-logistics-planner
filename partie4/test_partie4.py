"""Tests de la partie 4 : python -m partie4.test_partie4 (depuis la racine)"""
from partie4.csp import CSP, PALETTES, ac3, backtracking, csp_rayonnage, force_brute

VARIANTES = [(mrv, fc) for mrv in (False, True) for fc in (False, True)]


def en_ensemble(solutions):
    return {tuple(s[p] for p in PALETTES) for s in solutions}


def respecte_les_regles(s):
    """Les 11 règles du sujet, réécrites sans utiliser csp.py."""
    return (len(set(s.values())) == 7 and s["FR"] in (1, 2, 3) and s["UR"] in (1, 2, 3)
            and 5 <= s["CH"] <= 9 and abs(s["CH"] - s["FR"]) >= 5 and 1 <= s["LO"] <= 4
            and s["FG"] != 1 and abs(s["FG"] - s["LO"]) >= 2 and abs(s["EL"] - s["UR"]) <= 2
            and abs(s["EL"] - s["FG"]) >= 2 and abs(s["VR"] - s["CH"]) >= 2)


def test_petit_csp_generique():
    csp = CSP(["A", "B"], {"A": [1, 2, 3], "B": [1, 2, 3]}, [("A", "B", lambda a, b: a < b)])
    assert len(backtracking(csp).solutions) == 3
    assert ac3(csp)
    assert csp.domaines == {"A": [1, 2], "B": [2, 3]}


def test_force_brute_respecte_les_regles():
    from itertools import permutations
    attendu = {p for p in permutations(range(1, 10), 7)
               if respecte_les_regles(dict(zip(PALETTES, p)))}
    assert en_ensemble(force_brute(csp_rayonnage())) == attendu


def test_toutes_les_variantes_trouvent_les_memes_solutions():
    attendu = en_ensemble(force_brute(csp_rayonnage()))
    for avec_ac3 in (False, True):
        for mrv, fc in VARIANTES:
            csp = csp_rayonnage()
            if avec_ac3:
                assert ac3(csp)
            solutions = backtracking(csp, mrv, fc).solutions
            assert len(solutions) == len(attendu)
            assert en_ensemble(solutions) == attendu


def test_premiere_solution():
    for mrv, fc in VARIANTES:
        solutions = backtracking(csp_rayonnage(), mrv, fc, toutes=False).solutions
        assert len(solutions) == 1 and respecte_les_regles(solutions[0])


def test_ac3_retire_5_de_ch():
    csp = csp_rayonnage()
    assert 5 in csp.domaines["CH"]
    assert ac3(csp)
    assert 5 not in csp.domaines["CH"]


def test_ac3_detecte_un_domaine_vide():
    csp = CSP(["A", "B"], {"A": [2], "B": [1]}, [("A", "B", lambda a, b: a < b)])
    assert ac3(csp) is False


if __name__ == "__main__":
    for nom, test in list(globals().items()):
        if nom.startswith("test_"):
            test()
            print("OK ", nom)
