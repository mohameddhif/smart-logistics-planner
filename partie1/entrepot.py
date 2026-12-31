"""Questions 3 à 5 : génération, coûts et affichage de l'entrepôt."""
import random

from partie1.pile_file import Pile

# Les 12 points d'intérêt (indice = numéro du point, 0 = quai d'expédition).
POINTS = [(8, 23), (1, 3), (2, 11), (1, 20), (5, 6), (6, 15),
          (9, 2), (10, 10), (12, 18), (14, 5), (14, 14), (4, 22)]

# ----- Réglages : tout ce que le jury peut demander de changer -----
DIRECTIONS = [(-1, 0), (1, 0), (0, 1), (0, -1)]  # nord, sud, est, ouest
COUT_ALLEE, COUT_GLISSANT, COUT_ENCOMBRE = 1, 2, 3
CENTRES_ENCOMBRES = [0, 7]  # numéros des points d'intérêt concernés
RAYON_ENCOMBRE = 2          # distance de Manhattan
TAUX_GLISSANT = 0.05


class Entrepot:
    def __init__(self, P, Q, graine):
        self.P, self.Q, self.graine = P, Q, graine
        self.rng = random.Random(graine)
        # Un passage = paire de cases voisines sans mur entre elles.
        self.passages = set()
        self.encombrees = self._cases_encombrees()
        self.glissantes = self._cases_glissantes()

    # ----- Géométrie -----
    def cases(self):
        """Toutes les cases, classées ligne par ligne."""
        return [(l, c) for l in range(self.P) for c in range(self.Q)]

    def adjacentes(self, case):
        """Cases voisines sur la grille (nord, sud, est, ouest), murs ignorés."""
        l, c = case
        candidates = [(l + dl, c + dc) for dl, dc in DIRECTIONS]
        return [(i, j) for i, j in candidates if 0 <= i < self.P and 0 <= j < self.Q]

    def voisins(self, case):
        """Cases accessibles depuis `case` (sans mur)."""
        return [v for v in self.adjacentes(case) if frozenset((case, v)) in self.passages]

    # ----- Question 3 : labyrinthe parfait par DFS -----
    def generer_dfs(self):
        self.passages = set()
        depart = self.rng.choice(self.cases())
        visitees = {depart}
        pile = Pile()
        pile.empiler(depart)
        while not pile.est_vide():
            case = pile.sommet()
            libres = [v for v in self.adjacentes(case) if v not in visitees]
            if libres:
                suivante = self.rng.choice(libres)
                self.passages.add(frozenset((case, suivante)))
                visitees.add(suivante)
                pile.empiler(suivante)
            else:
                pile.depiler()  # retour arrière

    # ----- Question 4 : ouverture de passages -----
    def murs_interieurs(self):
        """Liste ordonnée (donc reproductible) des murs intérieurs restants."""
        murs = []
        for l, c in self.cases():
            for v in [(l + 1, c), (l, c + 1)]:  # sud et est : chaque mur une seule fois
                if v[0] < self.P and v[1] < self.Q and frozenset(((l, c), v)) not in self.passages:
                    murs.append(((l, c), v))
        return murs

    def ouvrir_passages(self, k):
        for a, b in self.rng.sample(self.murs_interieurs(), k):
            self.passages.add(frozenset((a, b)))

    # ----- Question 5 : coûts -----
    def _cases_encombrees(self):
        """Cases proches du quai (0) ou de la zone de tri (7)."""
        centres = [POINTS[n] for n in CENTRES_ENCOMBRES]
        return {(l, c) for l, c in self.cases()
                if any(abs(l - i) + abs(c - j) <= RAYON_ENCOMBRE for i, j in centres)}

    def _cases_glissantes(self):
        """5 % des cases ordinaires qui ne sont pas des points d'intérêt."""
        ordinaires = [x for x in self.cases()
                      if x not in self.encombrees and x not in POINTS]
        # Générateur séparé : le résultat ne dépend pas de l'ordre des appels.
        return set(random.Random(self.graine).sample(ordinaires, round(TAUX_GLISSANT * len(ordinaires))))

    def cout(self, case):
        """Coût pour ENTRER dans `case`."""
        if case in self.encombrees:
            return COUT_ENCOMBRE
        if case in self.glissantes:
            return COUT_GLISSANT
        return COUT_ALLEE

    # ----- Question 5 : affichage -----
    def afficher(self, chemins=None, explores=None, fichier=None):
        import matplotlib.pyplot as plt
        from matplotlib.patches import Rectangle

        fig, ax = plt.subplots(figsize=(12, 8))
        for l, c in self.cases():
            couleur = {COUT_ALLEE: "white", COUT_GLISSANT: "#cfe2f3", COUT_ENCOMBRE: "#f4b6b6"}[self.cout((l, c))]
            ax.add_patch(Rectangle((c, l), 1, 1, color=couleur, zorder=0))
        for l, c in explores or []:
            ax.plot(c + 0.5, l + 0.5, ".", color="gray", zorder=1)
        for (l, c), v in self.murs_interieurs():
            if v[0] == l + 1:  # mur sud
                ax.plot([c, c + 1], [l + 1, l + 1], "k", lw=1.2)
            else:              # mur est
                ax.plot([c + 1, c + 1], [l, l + 1], "k", lw=1.2)
        ax.add_patch(Rectangle((0, 0), self.Q, self.P, fill=False, lw=2.5))
        for chemin in chemins or []:
            ax.plot([c + 0.5 for _, c in chemin], [l + 0.5 for l, _ in chemin], lw=2.5, zorder=2)
        for n, (l, c) in enumerate(POINTS):
            ax.plot(c + 0.5, l + 0.5, "o", ms=16, color="#c00000" if n == 0 else "#0070c0", zorder=3)
            ax.text(c + 0.5, l + 0.5, str(n), color="white", ha="center", va="center", fontsize=8, zorder=4)
        ax.set_xlim(-0.1, self.Q + 0.1)
        ax.set_ylim(self.P + 0.1, -0.1)  # ligne 0 au nord
        ax.set_aspect("equal")
        ax.axis("off")
        if fichier:
            fig.savefig(fichier, dpi=110, bbox_inches="tight")
            plt.close(fig)
        else:
            plt.show()


def construire(graine):
    """L'entrepôt complet du groupe : 16 x 24, avec k = 40 + (G mod 31)."""
    e = Entrepot(16, 24, graine)
    e.generer_dfs()
    e.ouvrir_passages(40 + graine % 31)
    return e
