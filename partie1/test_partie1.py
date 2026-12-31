"""Tests de la partie 1 : python3 -m partie1.test_partie1 (depuis la racine)"""
from graine import G as GRAINE
from partie1.comparaison_q4 import bfs, dfs
from partie1.entrepot import POINTS, Entrepot, construire
from partie1.pile_file import File, Pile


def leve_index_error(f):
    try:
        f()
    except IndexError:
        return True
    return False


def test_pile_ordre_lifo():
    p = Pile()
    p.empiler(1); p.empiler(2); p.empiler(3)
    assert [p.depiler(), p.depiler(), p.depiler()] == [3, 2, 1]


def test_pile_sommet_ne_retire_pas():
    p = Pile()
    p.empiler(1); p.empiler(2)
    assert p.sommet() == 2 and p.sommet() == 2 and len(p) == 2


def test_pile_vide():
    p = Pile()
    assert p.est_vide() and len(p) == 0
    assert leve_index_error(p.depiler) and leve_index_error(p.sommet)
    p.empiler(1)
    assert not p.est_vide()
    p.depiler()
    assert p.est_vide() and leve_index_error(p.depiler)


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
    avant = set(e.passages)
    e.ouvrir_passages(k)
    assert len(e.passages) == 383 + k
    assert avant <= e.passages  # on abat des murs, on n'en ajoute jamais


def test_couts(G):
    e = construire(G)
    assert sum(e.cout(x) == 3 for x in e.cases()) == 22
    assert sum(e.cout(x) == 2 for x in e.cases()) == 18
    assert construire(G).passages == e.passages  # reproductible


def test_regles_de_cout(G):
    e = construire(G)
    assert e.cout((8, 23)) == 3 and e.cout((10, 10)) == 3  # quai et tri
    assert e.cout((10, 12)) == 3                           # distance 2 du tri
    assert e.cout((10, 13)) != 3                           # distance 3
    assert all(e.cout(x) == 1 for n, x in enumerate(POINTS) if n not in (0, 7))


def chemin_valide(e, chemin, depart, arrivee):
    return (chemin[0] == depart and chemin[-1] == arrivee
            and all(b in e.voisins(a) for a, b in zip(chemin, chemin[1:])))


def distance_en_pas(e, depart, arrivee):
    """Nombre minimal de pas, calculé niveau par niveau (indépendant de bfs)."""
    niveau, vues, pas = {depart}, {depart}, 0
    while arrivee not in niveau:
        niveau = {v for x in niveau for v in e.voisins(x)} - vues
        vues |= niveau
        pas += 1
    return pas


def test_comparaison_q4(G):
    depart, arrivee = POINTS[0], POINTS[1]
    parfait = Entrepot(16, 24, G)
    parfait.generer_dfs()
    assert bfs(parfait, depart, arrivee) == dfs(parfait, depart, arrivee)  # un seul chemin
    ouvert = construire(G)
    court, long = bfs(ouvert, depart, arrivee), dfs(ouvert, depart, arrivee)
    assert chemin_valide(ouvert, court, depart, arrivee)
    assert chemin_valide(ouvert, long, depart, arrivee)
    assert len(court) - 1 == distance_en_pas(ouvert, depart, arrivee)  # BFS : minimum de pas
    assert len(court) <= len(long)


def test_affichage(G):
    try:
        import matplotlib
    except ImportError:
        print("matplotlib absent : test d'affichage ignoré.")
        return
    matplotlib.use("Agg")  # dessine sans ouvrir de fenêtre
    import matplotlib.pyplot as plt

    e = construire(G)
    chemin = bfs(e, POINTS[0], POINTS[1])
    figures, montrer = [], plt.show
    plt.show = lambda: figures.append(plt.gcf())
    try:
        e.afficher(chemins=[chemin], explores=chemin[:5])
    finally:
        plt.show = montrer
    ax = figures[0].axes[0]
    assert len(ax.patches) == 384 + 1  # les cases et le contour
    assert sorted(int(t.get_text()) for t in ax.texts) == list(range(12))
    # murs + cases explorées + un chemin + les 12 points
    assert len(ax.lines) == len(e.murs_interieurs()) + 5 + 1 + 12
    plt.close(figures[0])


if __name__ == "__main__":
    test_pile_ordre_lifo(); test_pile_sommet_ne_retire_pas(); test_pile_vide()
    test_file()
    for G in (GRAINE, 0, 9999):  # la graine du groupe, puis les deux extrêmes
        test_labyrinthe_parfait(G); test_couts(G)
        test_regles_de_cout(G); test_comparaison_q4(G)
    test_affichage(GRAINE)
    print("Tous les tests passent.")
