"""Partie 4 - Smart Logistics Planner : résolution du problème de rayonnage.

Le module est indépendant des parties 1, 2 et 3.
Python 3 ; aucune bibliothèque externe nécessaire.
"""
from copy import deepcopy

VARIABLES = ("FR", "UR", "CH", "LO", "FG", "EL", "VR")


def construire_csp():
    """Construit le CSP du sujet (domaines unaires + contraintes binaires)."""
    domaines = {
        "FR": set(range(1, 4)),       # frais : emplacements 1 à 3
        "UR": set(range(1, 4)),       # urgent : emplacements 1 à 3
        "CH": set(range(5, 10)),      # chimique : emplacements 5 à 9
        "LO": set(range(1, 5)),       # lourd : emplacements 1 à 4
        "FG": set(range(2, 10)),      # fragile : pas en 1
        "EL": set(range(1, 10)),
        "VR": set(range(1, 10)),
    }

    contraintes = []
    # Règle 1 : toutes les palettes occupent des emplacements différents.
    for i, x in enumerate(VARIABLES):
        for y in VARIABLES[i + 1:]:
            contraintes.append((x, y, lambda a, b: a != b))

    # Règles 5, 8, 9, 10 et 11.
    contraintes.extend([
        ("CH", "FR", lambda ch, fr: abs(ch - fr) >= 5),
        ("FG", "LO", lambda fg, lo: abs(fg - lo) >= 2),
        ("EL", "UR", lambda el, ur: abs(el - ur) <= 2),
        ("EL", "FG", lambda el, fg: abs(el - fg) >= 2),
        ("VR", "CH", lambda vr, ch: abs(vr - ch) >= 2),
    ])
    return CSP(VARIABLES, domaines, contraintes)


class CSP:
    """CSP générique avec domaines finis et contraintes binaires.

    Une contrainte est un triplet (X, Y, fonction) où fonction(x, y)
    renvoie True si les deux valeurs sont compatibles.
    Les contraintes unaires sont représentées en réduisant les domaines.
    """
    def __init__(self, variables, domaines, contraintes):
        self.variables = tuple(variables)
        self.domaines = {v: set(domaines[v]) for v in self.variables}
        self.contraintes = list(contraintes)
        for x, y, _ in self.contraintes:
            if x not in self.domaines or y not in self.domaines:
                raise ValueError(f"Variable inconnue dans la contrainte : {(x, y)}")

    def compatibles(self, x, vx, y, vy):
        """Vérifie toutes les contraintes reliant x et y, dans le bon sens."""
        for a, b, predicat in self.contraintes:
            if a == x and b == y and not predicat(vx, vy):
                return False
            if a == y and b == x and not predicat(vy, vx):
                return False
        return True

    def voisins(self, variable):
        resultat = set()
        for x, y, _ in self.contraintes:
            if x == variable:
                resultat.add(y)
            elif y == variable:
                resultat.add(x)
        return resultat

    def copie(self):
        return CSP(self.variables, self.domaines, self.contraintes)


def _choisir_variable(csp, affectation, domaines, mrv):
    non_affectees = [v for v in csp.variables if v not in affectation]
    if not mrv:
        return non_affectees[0]

    # MRV : domaine restant le plus petit ; degré : plus de voisins non affectés.
    ordre = {v: i for i, v in enumerate(csp.variables)}
    return min(
        non_affectees,
        key=lambda v: (
            len(domaines[v]),
            -sum(1 for voisin in csp.voisins(v) if voisin not in affectation),
            ordre[v],
        ),
    )


def _forward_checking(csp, variable, valeur, affectation, domaines):
    """Réduit les domaines des voisins non affectés ; False si un domaine se vide."""
    for voisin in csp.voisins(variable):
        if voisin in affectation:
            continue
        domaines[voisin] = {
            v for v in domaines[voisin]
            if csp.compatibles(variable, valeur, voisin, v)
        }
        if not domaines[voisin]:
            return False
    return True


def backtracking(csp, mrv=False, fc=False):
    """Énumère toutes les solutions et retourne solutions + statistiques.

    nodes : nombre d'appels récursifs, racine comprise.
    backtracks : nombre de nœuds non terminaux qui ne peuvent mener à aucune
                 affectation (aucune valeur admissible ou domaine vidé).
    """
    stats = {"nodes": 0, "backtracks": 0}
    solutions = []

    def rec(affectation, domaines):
        stats["nodes"] += 1
        if len(affectation) == len(csp.variables):
            solutions.append(dict(affectation))
            return True

        variable = _choisir_variable(csp, affectation, domaines, mrv)
        a_trouve_une_suite = False
        valeurs = sorted(domaines[variable])

        for valeur in valeurs:
            if all(
                csp.compatibles(variable, valeur, autre, val_autre)
                for autre, val_autre in affectation.items()
            ):
                nouvelle_affectation = dict(affectation)
                nouvelle_affectation[variable] = valeur
                nouveaux_domaines = {v: set(d) for v, d in domaines.items()}

                if fc and not _forward_checking(
                    csp, variable, valeur, nouvelle_affectation, nouveaux_domaines
                ):
                    # Une valeur a été essayée, mais elle provoque un domaine vide :
                    # la branche doit être abandonnée (retour arrière anticipé).
                    stats["backtracks"] += 1
                    continue

                # Les domaines des variables affectées n'interviennent plus.
                suite = rec(nouvelle_affectation, nouveaux_domaines)
                a_trouve_une_suite = suite or a_trouve_une_suite

        if not a_trouve_une_suite:
            stats["backtracks"] += 1
        return a_trouve_une_suite

    rec({}, {v: set(d) for v, d in csp.domaines.items()})
    return {
        "solutions": solutions,
        "n_solutions": len(solutions),
        "nodes": stats["nodes"],
        "backtracks": stats["backtracks"],
    }


def ac3(csp):
    """Applique AC-3 en place ; renvoie False si un domaine devient vide."""
    arcs = []
    for x, y, _ in csp.contraintes:
        arcs.append((x, y))
        arcs.append((y, x))

    def revise(x, y):
        a_retirer = set()
        for vx in csp.domaines[x]:
            if not any(csp.compatibles(x, vx, y, vy) for vy in csp.domaines[y]):
                a_retirer.add(vx)
        if a_retirer:
            csp.domaines[x].difference_update(a_retirer)
            return True
        return False

    while arcs:
        x, y = arcs.pop(0)
        if revise(x, y):
            if not csp.domaines[x]:
                return False
            for z in csp.voisins(x) - {y}:
                arcs.append((z, x))
    return True


def construire_csp_camera():
    """CSP de Q23 : FR, UR et EL doivent être aux emplacements 1 ou 2."""
    csp = construire_csp()
    csp.domaines["FR"] &= {1, 2}
    csp.domaines["UR"] &= {1, 2}
    csp.domaines["EL"] &= {1, 2}
    return csp


def comparer_variantes():
    """Lance les cinq variantes demandées en Q21 et renvoie leurs résultats."""
    import time
    variantes = [
        ("Backtracking simple", False, False, False),
        ("MRV et degré", True, False, False),
        ("Forward checking", False, True, False),
        ("MRV, degré et forward checking", True, True, False),
        ("AC-3 puis MRV, degré et forward checking", True, True, True),
    ]
    resultats = []
    for nom, mrv, fc, pre_ac3 in variantes:
        csp = construire_csp()
        if pre_ac3:
            ac3(csp)
        debut = time.perf_counter()
        resultat = backtracking(csp, mrv=mrv, fc=fc)
        duree_ms = (time.perf_counter() - debut) * 1000
        resultats.append({
            "variante": nom,
            "n_solutions": resultat["n_solutions"],
            "nodes": resultat["nodes"],
            "backtracks": resultat["backtracks"],
            "temps_ms": duree_ms,
        })
    return resultats


if __name__ == "__main__":
    csp = construire_csp()
    print("Domaines initiaux :", {v: sorted(d) for v, d in csp.domaines.items()})
    resultat = backtracking(csp)
    print("Q20 :", {k: v for k, v in resultat.items() if k != "solutions"})
    print("Une solution :", resultat["solutions"][0] if resultat["solutions"] else None)
    print("\nQ21 :")
    for ligne in comparer_variantes():
        print(ligne)
    csp_ac3 = construire_csp()
    avant = {v: sorted(d) for v, d in csp_ac3.domaines.items()}
    ok = ac3(csp_ac3)
    apres = {v: sorted(d) for v, d in csp_ac3.domaines.items()}
    print("\nQ22 AC-3 :", ok)
    print("Avant :", avant)
    print("Après :", apres)
    camera = construire_csp_camera()
    camera_ok = ac3(camera)
    camera_resultat = backtracking(construire_csp_camera(), mrv=True, fc=True)
    print("\nQ23 AC-3 seul :", camera_ok)
    print("Q23 backtracking :", {k: v for k, v in camera_resultat.items() if k != "solutions"})
