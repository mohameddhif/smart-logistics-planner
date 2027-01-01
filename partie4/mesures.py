"""Mesures de la partie 4.  Lancer :  python -m partie4.mesures (depuis la racine)"""
import time

from partie4.csp import PALETTES, ac3, backtracking, csp_rayonnage, force_brute

# nom, mrv, fc, ac3 avant la recherche
VARIANTES = [
    ("Backtracking simple", False, False, False),
    ("+ MRV et degré", True, False, False),
    ("+ forward checking", False, True, False),
    ("+ MRV, degré et forward checking", True, True, False),
    ("AC-3 puis MRV, degré et forward checking", True, True, True),
]


def lancer(mrv, fc, avec_ac3, toutes):
    csp = csp_rayonnage()
    debut = time.perf_counter()
    if avec_ac3:
        ac3(csp)
    resultat = backtracking(csp, mrv, fc, toutes)
    return resultat, (time.perf_counter() - debut) * 1000


def tableau(toutes, repetitions=100):
    print("| Variante | Solutions | Nœuds visités | Retours arrière | Temps (ms) |")
    print("|---|---|---|---|---|")
    for nom, mrv, fc, avec_ac3 in VARIANTES:
        essais = [lancer(mrv, fc, avec_ac3, toutes) for _ in range(repetitions)]
        r = essais[0][0]
        temps = sorted(t for _, t in essais)[repetitions // 2]  # temps médian
        print(f"| {nom} | {len(r.solutions)} | {r.noeuds} | {r.retours} | {temps:.2f} |")


def domaines_avant_apres():
    csp = csp_rayonnage()
    avant = {p: list(csp.domaines[p]) for p in PALETTES}
    print("AC-3 renvoie", ac3(csp))
    for p in PALETTES:
        print(f"  {p} : {avant[p]} -> {csp.domaines[p]}")


if __name__ == "__main__":
    print("Q19 : sans la règle 1 :", 9 ** 7, "; avec la règle 1 : 181440")
    debut = time.perf_counter()
    print("Force brute :", len(force_brute(csp_rayonnage())), "solutions en",
          round((time.perf_counter() - debut) * 1000), "ms")
    print("\nToutes les solutions"); tableau(toutes=True)
    print("\nPremière solution seulement"); tableau(toutes=False)
    print("\nQ22"); domaines_avant_apres()
