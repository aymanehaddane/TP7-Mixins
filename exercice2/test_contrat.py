import io
import unittest
from contextlib import redirect_stdout
from contrat import Contrat


class TestContrat(unittest.TestCase):
    def modifier(self, contrat, texte):
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            contrat.modifier(texte)
        return sortie.getvalue()

    def test_modifier(self):
        c = Contrat(1, "Initial")
        self.modifier(c, "Révisé")
        self.assertEqual(c.description, "Révisé")

    def test_journal(self):
        c = Contrat(1, "Initial")
        self.assertIn("Modification du contrat 1", self.modifier(c, "Révisé"))

    def test_historique(self):
        c = Contrat(1, "Initial")
        self.assertEqual(c.historique, [])
        self.modifier(c, "Révisé")
        self.assertEqual(len(c.historique), 1)
        self.assertEqual(c.historique[0][1]["description"], "Initial")

    def test_to_json(self):
        c = Contrat(1, "Initial")
        self.modifier(c, "Révisé")
        self.assertEqual(c.to_json(), '{"id": 1, "description": "Révisé"}')

    def test_from_json(self):
        c = Contrat.from_json('{"id": 2, "description": "Test"}')
        self.assertEqual(c.id, 2)
        self.assertEqual(c.description, "Test")
        self.assertEqual(c.historique, [])


if __name__ == "__main__":
    unittest.main()
