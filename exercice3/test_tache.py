import io
import unittest
from contextlib import redirect_stdout
from tache import Tâche


def silencieux(fonction, *args):
    sortie = io.StringIO()
    with redirect_stdout(sortie):
        resultat = fonction(*args)
    return resultat, sortie.getvalue()


class TestTache(unittest.TestCase):
    def test_creation(self):
        t, sortie = silencieux(Tâche, "Rapport", "V1")
        self.assertEqual(t.titre, "Rapport")
        self.assertEqual(t.description, "V1")
        self.assertIsNotNone(t.date_creation)
        self.assertIn("Création", sortie)

    def test_titre_invalide(self):
        for titre in ["", "   ", None, 123]:
            with self.assertRaises(ValueError):
                silencieux(Tâche, titre, "V1")

    def test_titre_vide_apres_creation(self):
        t, _ = silencieux(Tâche, "Rapport", "V1")
        t.titre = ""
        with self.assertRaises(ValueError):
            silencieux(t.mettre_a_jour, "V2")
        self.assertEqual(t.description, "V1")

    def test_mise_a_jour(self):
        t, _ = silencieux(Tâche, "Rapport", "V1")
        _, sortie = silencieux(t.mettre_a_jour, "V2")
        self.assertEqual(t.description, "V2")
        self.assertIn("Mise à jour", sortie)

    def test_historique(self):
        t, _ = silencieux(Tâche, "Rapport", "V1")
        silencieux(t.mettre_a_jour, "V2")
        silencieux(t.mettre_a_jour, "V3")
        self.assertEqual([d for _, d in t.historique], ["V1", "V2"])

    def test_afficher_historique(self):
        t, _ = silencieux(Tâche, "Rapport", "V1")
        silencieux(t.mettre_a_jour, "V2")
        _, sortie = silencieux(t.afficher_historique)
        self.assertIn("V1", sortie)


if __name__ == "__main__":
    unittest.main()
