"""Partie 4 - Le rayonnage : ranger 7 palettes dans 9 emplacements (questions 19 à 22).

Un CSP (problème de satisfaction de contraintes), c'est :
  - des variables   : les palettes ;
  - des domaines    : les emplacements encore possibles pour chaque palette ;
  - des contraintes : les règles à respecter.

Lancer la démonstration :  python -m partie4.csp   (depuis la racine du dépôt)
"""
from itertools import combinations, permutations

# Ordre imposé par la question 20
PALETTES = ["FR", "UR", "CH", "LO", "FG", "EL", "VR"]
EMPLACEMENTS = range(1, 10)

NOMS = {
    "FR": "Produits frais",
    "UR": "Commande urgente",
    "CH": "Produits chimiques",
    "LO": "Charge lourde",
    "FG": "Articles fragiles",
    "EL": "Électronique",
    "VR": "Vrac",
}


class Resultat:
    """Ce que renvoie backtracking."""

    def __init__(self, solutions, noeuds, retours):
        self.solutions = solutions  # liste de dictionnaires {palette: emplacement}
        self.noeuds = noeuds        # nombre d'appels récursifs
        self.retours = retours      # fois où aucune valeur ne convient


# ---------------------------------------------------------------- Question 19
class CSP:
    """CSP générique : rien ici ne parle de palettes."""

    def __init__(self, variables, domaines, contraintes):
        """contraintes : liste de triplets (X, Y, fonction), où fonction(x, y)
        renvoie True si X = x et Y = y vont ensemble."""
        self.variables = list(variables)
        self.domaines = {v: list(domaines[v]) for v in self.variables}
        self.contraintes = list(contraintes)

        # regles[X][Y] : les fonctions à vérifier entre X et Y, dans les deux sens
        self.regles = {v: {} for v in self.variables}
        for X, Y, f in self.contraintes:
            self.regles[X].setdefault(Y, []).append(f)
            self.regles[Y].setdefault(X, []).append(lambda y, x, f=f: f(x, y))

    def reduire(self, X, condition):
        """Contrainte unaire : garder seulement les valeurs qui la respectent."""
        self.domaines[X] = [x for x in self.domaines[X] if condition(x)]

    def compatible(self, X, x, Y, y):
        """X = x et Y = y respectent-ils toutes les règles entre X et Y ?"""
        return all(f(x, y) for f in self.regles[X].get(Y, []))


def csp_rayonnage():
    """Encode les 11 règles du sujet."""
    contraintes = []

    # Règle 1 : tous différents, donc une contrainte pour chacune des 21 paires
    for X, Y in combinations(PALETTES, 2):
        contraintes.append((X, Y, lambda x, y: x != y))

    # Règles entre deux palettes
    contraintes += [
        ("CH", "FR", lambda ch, fr: abs(ch - fr) >= 5),  # règle 5
        ("FG", "LO", lambda fg, lo: abs(fg - lo) >= 2),  # règle 8
        ("EL", "UR", lambda el, ur: abs(el - ur) <= 2),  # règle 9
        ("EL", "FG", lambda el, fg: abs(el - fg) >= 2),  # règle 10
        ("VR", "CH", lambda vr, ch: abs(vr - ch) >= 2),  # règle 11
    ]

    csp = CSP(PALETTES, {p: EMPLACEMENTS for p in PALETTES}, contraintes)

    # Règles sur une seule palette : elles réduisent directement le domaine
    csp.reduire("FR", lambda e: e <= 3)  # règle 2
    csp.reduire("UR", lambda e: e <= 3)  # règle 3
    csp.reduire("CH", lambda e: e >= 5)  # règle 4
    csp.reduire("LO", lambda e: e <= 4)  # règle 6
    csp.reduire("FG", lambda e: e != 1)  # règle 7
    return csp


# ----------------------------------------------------------- Questions 20 et 21
def valeurs_possibles(csp, X, affectation, domaines):
    """Valeurs de X compatibles avec les palettes déjà placées."""
    return [x for x in domaines[X]
            if all(csp.compatible(X, x, Y, y) for Y, y in affectation.items())]


def choisir_variable(csp, affectation, domaines, mrv):
    """Sans MRV : la première variable libre. Avec MRV : celle qui a le moins de
    valeurs possibles ; à égalité, celle qui a le plus de contraintes avec les
    autres variables libres (heuristique du degré)."""
    libres = [v for v in csp.variables if v not in affectation]
    if not mrv:
        return libres[0]

    def priorite(X):
        choix = len(valeurs_possibles(csp, X, affectation, domaines))
        degre = sum(len(csp.regles[X].get(Y, [])) for Y in libres)
        return (choix, -degre)

    return min(libres, key=priorite)


def filtrer(csp, X, x, affectation, domaines):
    """Forward checking : après X = x, retirer des domaines des variables libres
    les valeurs devenues impossibles. Renvoie None si un domaine devient vide."""
    nouveaux = dict(domaines)
    nouveaux[X] = [x]
    for Y in csp.regles[X]:
        if Y not in affectation:
            nouveaux[Y] = [y for y in domaines[Y] if csp.compatible(X, x, Y, y)]
            if not nouveaux[Y]:
                return None
    return nouveaux


def backtracking(csp, mrv=False, fc=False, toutes=True):
    """Retour arrière. toutes=True : chercher toutes les solutions.
    toutes=False : s'arrêter à la première."""
    solutions = []
    noeuds = 0
    retours = 0

    def explorer(affectation, domaines):
        """Renvoie True quand il faut arrêter la recherche."""
        nonlocal noeuds, retours
        noeuds += 1

        if len(affectation) == len(csp.variables):
            solutions.append(dict(affectation))
            return not toutes

        X = choisir_variable(csp, affectation, domaines, mrv)
        bloque = True
        for x in valeurs_possibles(csp, X, affectation, domaines):
            affectation[X] = x                       # essayer
            suite = filtrer(csp, X, x, affectation, domaines) if fc else domaines
            if suite is not None:
                bloque = False
                if explorer(affectation, suite):     # continuer
                    return True
            del affectation[X]                       # revenir en arrière
        if bloque:
            retours += 1
        return False

    explorer({}, csp.domaines)
    return Resultat(solutions, noeuds, retours)


# ---------------------------------------------------------------- Question 22
def ac3(csp):
    """Rend tous les arcs cohérents en réduisant csp.domaines sur place.
    Renvoie False si un domaine devient vide, True sinon."""
    a_verifier = [(X, Y) for X in csp.variables for Y in csp.regles[X]]
    while a_verifier:
        X, Y = a_verifier.pop(0)
        # Garder x seulement s'il existe au moins un y compatible dans Y
        gardees = [x for x in csp.domaines[X]
                   if any(csp.compatible(X, x, Y, y) for y in csp.domaines[Y])]
        if len(gardees) < len(csp.domaines[X]):
            csp.domaines[X] = gardees
            if not gardees:
                return False
            # X a changé : revérifier les autres variables liées à X
            for Z in csp.regles[X]:
                if Z != Y and (Z, X) not in a_verifier:
                    a_verifier.append((Z, X))
    return True


# --------------------------------------------------------------- Vérification
def force_brute(csp):
    """Teste tous les rangements sans doublon (181 440 pour le rayonnage).
    Sert seulement à contrôler le résultat du backtracking."""
    solutions = []
    for places in permutations(EMPLACEMENTS, len(csp.variables)):
        rangement = dict(zip(csp.variables, places))
        if (all(rangement[v] in csp.domaines[v] for v in csp.variables)
                and all(f(rangement[X], rangement[Y]) for X, Y, f in csp.contraintes)):
            solutions.append(rangement)
    return solutions


# ------------------------------------------------------------------ Affichage
def afficher_rayonnage(solution):
    """Affiche le rayonnage terminé. C'est la fonction à appeler dans main.py."""
    contenu = {emplacement: palette for palette, emplacement in solution.items()}
    print("quai |" + "|".join(f" {contenu.get(e, '--')} " for e in EMPLACEMENTS) + "| fond")
    print("     |" + "|".join(f" {e:^2} " for e in EMPLACEMENTS) + "|")
    for e in EMPLACEMENTS:
        print(f"  {e} : {NOMS.get(contenu.get(e), '(libre)')}")


def demonstration():
    """Nombre de rangements possibles, et affichage du premier."""
    resultat = backtracking(csp_rayonnage(), mrv=True, fc=True)
    print(f"{len(resultat.solutions)} rangements possibles. Le premier trouvé :")
    afficher_rayonnage(resultat.solutions[0])


if __name__ == "__main__":
    demonstration()
