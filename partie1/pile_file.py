"""Questions 1 et 2 : Pile (LIFO) et File (FIFO)."""


class Pile:
    """Pile basée sur une liste Python : le sommet est la fin de la liste."""

    def __init__(self):
        self._elements = []

    def empiler(self, x):
        self._elements.append(x)

    def depiler(self):
        if self.est_vide():
            raise IndexError("depiler() sur une pile vide")
        return self._elements.pop()

    def sommet(self):
        if self.est_vide():
            raise IndexError("sommet() sur une pile vide")
        return self._elements[-1]

    def est_vide(self):
        return len(self._elements) == 0

    def __len__(self):
        return len(self._elements)


class File:
    """File construite avec deux piles (entrée et sortie).

    defiler() est en O(1) amorti : chaque élément est empilé au plus deux fois
    et dépilé au plus deux fois pendant toute sa vie.
    """

    def __init__(self):
        self._entree = Pile()
        self._sortie = Pile()

    def enfiler(self, x):
        self._entree.empiler(x)

    def defiler(self):
        if self._sortie.est_vide():
            # Le transfert inverse l'ordre : le plus ancien arrive au sommet.
            while not self._entree.est_vide():
                self._sortie.empiler(self._entree.depiler())
        if self._sortie.est_vide():
            raise IndexError("defiler() sur une file vide")
        return self._sortie.depiler()

    def est_vide(self):
        return len(self) == 0

    def __len__(self):
        return len(self._entree) + len(self._sortie)
