"""Tests de validation de la Partie 4. Lancer : python -m partie4.test_partie4"""
import unittest
from partie4.csp import (
    construire_csp, construire_csp_camera, backtracking, ac3,
    comparer_variantes,
)


class TestPartie4(unittest.TestCase):
    def test_domaines_unaires(self):
        csp = construire_csp()
        self.assertEqual(csp.domaines["FR"], {1, 2, 3})
        self.assertEqual(csp.domaines["UR"], {1, 2, 3})
        self.assertEqual(csp.domaines["CH"], {5, 6, 7, 8, 9})
        self.assertEqual(csp.domaines["LO"], {1, 2, 3, 4})
        self.assertEqual(csp.domaines["FG"], {2, 3, 4, 5, 6, 7, 8, 9})

    def test_backtracking_solution_valide(self):
        resultat = backtracking(construire_csp())
        self.assertGreater(resultat["n_solutions"], 0)
        for sol in resultat["solutions"]:
            self.assertEqual(len(set(sol.values())), 7)
            self.assertTrue(1 <= sol["FR"] <= 3)
            self.assertTrue(1 <= sol["UR"] <= 3)
            self.assertTrue(5 <= sol["CH"] <= 9)
            self.assertTrue(1 <= sol["LO"] <= 4)
            self.assertNotEqual(sol["FG"], 1)
            self.assertGreaterEqual(abs(sol["CH"] - sol["FR"]), 5)
            self.assertGreaterEqual(abs(sol["FG"] - sol["LO"]), 2)
            self.assertLessEqual(abs(sol["EL"] - sol["UR"]), 2)
            self.assertGreaterEqual(abs(sol["EL"] - sol["FG"]), 2)
            self.assertGreaterEqual(abs(sol["VR"] - sol["CH"]), 2)

    def test_toutes_variantes_meme_nombre_solutions(self):
        resultats = comparer_variantes()
        nombres = {r["n_solutions"] for r in resultats}
        self.assertEqual(len(nombres), 1)

    def test_ac3_ne_supprime_pas_toutes_les_valeurs(self):
        csp = construire_csp()
        self.assertTrue(ac3(csp))
        self.assertTrue(all(csp.domaines[v] for v in csp.variables))

    def test_camera_arc_coherent_mais_insatisfiable(self):
        csp = construire_csp_camera()
        self.assertTrue(ac3(csp))  # AC-3 ne détecte pas cette contradiction globale.
        resultat = backtracking(construire_csp_camera(), mrv=True, fc=True)
        self.assertEqual(resultat["n_solutions"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
