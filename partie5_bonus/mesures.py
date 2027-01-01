"""Mesures du bonus : python -m partie5_bonus.mesures (depuis la racine, quelques minutes)

Affiche les tableaux et, si matplotlib est installé, dessine courbes_bonus.png.
"""
import random
import time
from pathlib import Path

from graine import G
from partie5_bonus.branch_and_bound import branch_and_bound, held_karp

LIMITE = 60  # secondes par exécution, imposé par le sujet
ESSAIS = 5   # matrices différentes pour chaque taille


def matrice_aleatoire(n, rng):
    """Matrice symétrique n x n, avec des coûts entiers de 1 à 100."""
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            M[i][j] = M[j][i] = rng.randint(1, 100)
    return M


def chronometrer(fonction, *args, **options):
    """Renvoie (résultat, secondes), ou (None, None) si la limite est dépassée."""
    debut = time.perf_counter()
    try:
        resultat = fonction(*args, **options)
    except TimeoutError:
        return None, None
    return resultat, time.perf_counter() - debut


def texte(secondes):
    return f"> {LIMITE}" if secondes > LIMITE else f"{secondes:.4f}"


def mediane(valeurs):
    return sorted(valeurs)[len(valeurs) // 2]


def matrices(n):
    """ESSAIS matrices de taille n, toujours les mêmes pour un G donné."""
    rng = random.Random(G + n)
    return [matrice_aleatoire(n, rng) for _ in range(ESSAIS)]


def mesurer():
    """Temps et nœuds : médiane sur ESSAIS matrices. « Pire » : la plus lente."""
    temps_bb, temps_fine, temps_hk = {}, {}, {}

    print("| n | B&B (s) | B&B pire (s) | B&B nœuds | B&B borne fine (s) | nœuds "
          "| Held-Karp (s) | états |")
    print("|---|---|---|---|---|---|---|---|")
    for n in (4, 6, 8, 10, 12, 14):
        t_bb, n_bb, t_fine, n_fine, t_hk = [], [], [], [], []
        for M in matrices(n):
            hk, t = chronometrer(held_karp, M)
            t_hk.append(t)
            for temps, noeuds, fine in ((t_bb, n_bb, False), (t_fine, n_fine, True)):
                r, t = chronometrer(branch_and_bound, M, borne_fine=fine, limite=LIMITE)
                assert r is None or r[0] == hk[0], "les méthodes exactes doivent être d'accord"
                temps.append(t if r else float("inf"))
                noeuds.append(r[2] if r else float("inf"))
        temps_bb[n], temps_fine[n], temps_hk[n] = mediane(t_bb), mediane(t_fine), mediane(t_hk)
        print(f"| {n} | {texte(temps_bb[n])} | {texte(max(t_bb))} | {mediane(n_bb)} "
              f"| {texte(temps_fine[n])} | {mediane(n_fine)} "
              f"| {texte(temps_hk[n])} | {hk[2]} |", flush=True)

    print("\nHeld-Karp seul (une matrice par taille)")
    print("| n | Temps (s) | États | (n - 1) * 2^(n - 2) |")
    print("|---|---|---|---|")
    for n in (15, 16, 17, 18):
        hk, temps_hk[n] = chronometrer(held_karp, matrices(n)[0])
        print(f"| {n} | {temps_hk[n]:.2f} | {hk[2]} | {(n - 1) * 2 ** (n - 2)} |", flush=True)

    print("\nEffet du bon départ (nœuds visités, médiane)")
    print("| n | Départ à l'infini | Départ avec le plus proche voisin |")
    print("|---|---|---|")
    for n in (8, 10, 12):
        sans = mediane([branch_and_bound(M, bon_depart=False)[2] for M in matrices(n)])
        avec = mediane([branch_and_bound(M)[2] for M in matrices(n)])
        print(f"| {n} | {sans} | {avec} |", flush=True)
    return temps_bb, temps_fine, temps_hk


def dessiner(temps_bb, temps_fine, temps_hk):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib n'est pas installé : pas de dessin.")
        return
    for nom, temps, style in (("Branch and Bound", temps_bb, "o-"),
                              ("Branch and Bound, borne fine", temps_fine, "^-"),
                              ("Held-Karp", temps_hk, "s-")):
        points = [(n, t) for n, t in temps.items() if t <= LIMITE]
        plt.plot([n for n, _ in points], [t for _, t in points], style, label=nom)
    plt.axhline(LIMITE, color="gray", linestyle="--", label="limite de 60 s")
    plt.yscale("log")
    plt.xlabel("nombre de points n")
    plt.ylabel("temps (s), échelle logarithmique")
    plt.title("Deux méthodes exactes pour la tournée")
    plt.legend()
    plt.grid(alpha=0.3)
    fichier = Path(__file__).with_name("courbes_bonus.png")
    plt.savefig(fichier, dpi=130, bbox_inches="tight")
    print("\nCourbes enregistrées dans", fichier.name)


if __name__ == "__main__":
    dessiner(*mesurer())
