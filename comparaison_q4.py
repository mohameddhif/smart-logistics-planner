"""Question 4 : BFS et DFS sur le labyrinthe parfait puis sur l'entrepôt ouvert."""
from entrepot import POINTS, Entrepot, construire
from pile_file import File, Pile


def chercher(e, depart, arrivee, frontiere, ajouter, retirer):
    """Même algorithme pour les deux : seule la structure de la frontière change."""
    ajouter(frontiere, [depart])
    vues = set()
    while not frontiere.est_vide():
        chemin = retirer(frontiere)
        case = chemin[-1]
        if case == arrivee:
            return chemin
        if case in vues:
            continue
        vues.add(case)
        for v in e.voisins(case):
            if v not in vues:
                ajouter(frontiere, chemin + [v])
    return None


def bfs(e, depart, arrivee):
    return chercher(e, depart, arrivee, File(), File.enfiler, File.defiler)


def dfs(e, depart, arrivee):
    return chercher(e, depart, arrivee, Pile(), Pile.empiler, Pile.depiler)


if __name__ == "__main__":
    G = 2026  # remplacer par la graine du groupe
    parfait = Entrepot(16, 24, G)
    parfait.generer_dfs()
    for nom, e in [("parfait", parfait), ("ouvert", construire(G))]:
        for algo in (bfs, dfs):
            chemin = algo(e, POINTS[0], POINTS[1])
            cout = sum(e.cout(x) for x in chemin[1:])
            print(f"{nom:8} {algo.__name__}: {len(chemin) - 1} pas, coût {cout}")
