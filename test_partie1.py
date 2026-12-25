"""Tests de la partie 1 : python3 test_partie1.py"""
from entrepot import Entrepot, construire
from pile_file import File, Pile


def leve_index_error(f):
    try:
        f()
    except IndexError:
        return True
    return False


def test_pile():
    p = Pile()
    assert p.est_vide() and len(p) == 0
    p.empiler(1); p.empiler(2)
    assert p.sommet() == 2 and p.depiler() == 2 and len(p) == 1
    p.depiler()
    assert leve_index_error(p.depiler) and leve_index_error(p.sommet)


def test_file():
    f = File()
    f.enfiler(1); f.enfiler(2)
    assert f.defiler() == 1
    f.enfiler(3)
    assert f.defiler() == 2 and f.defiler() == 3 and f.est_vide()
    assert leve_index_error(f.defiler)


def atteignables(e, depart):
    vus, pile = {depart}, [depart]
    while pile:
        for v in e.voisins(pile.pop()):
            if v not in vus:
                vus.add(v); pile.append(v)
    return vus


def test_labyrinthe_parfait(G):
    e = Entrepot(16, 24, G)
    e.generer_dfs()
    assert len(e.passages) == 16 * 24 - 1
    assert len(atteignables(e, (0, 0))) == 16 * 24
    assert all(a in e.voisins(b) for a in e.cases() for b in e.voisins(a))
    k = 40 + G % 31
    e.ouvrir_passages(k)
    assert len(e.passages) == 383 + k


def test_couts(G):
    e = construire(G)
    assert sum(e.cout(x) == 3 for x in e.cases()) == 22
    assert sum(e.cout(x) == 2 for x in e.cases()) == 18
    assert construire(G).passages == e.passages  # reproductible


if __name__ == "__main__":
    test_pile(); test_file()
    for G in (0, 2026, 9999):
        test_labyrinthe_parfait(G); test_couts(G)
    print("Tous les tests passent.")
