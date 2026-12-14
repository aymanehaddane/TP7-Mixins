import io
import unittest
from contextlib import redirect_stdout
from document import Document, Validable


class TestDocument(unittest.TestCase):
    def test_sauvegarder(self):
        doc = Document("Rapport", "Contenu")
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            doc.sauvegarder()
        texte = sortie.getvalue()
        self.assertIn("[LOG] Action à", texte)
        self.assertIn("Validation OK", texte)
        self.assertIn("Document 'Rapport' sauvegardé.", texte)

    def test_titre_manquant(self):
        for titre in ["", None]:
            with self.assertRaises(ValueError):
                with redirect_stdout(io.StringIO()):
                    Document(titre, "Contenu").sauvegarder()

    def test_to_json(self):
        doc = Document("Rapport", "Contenu")
        self.assertEqual(doc.to_json(), '{"titre": "Rapport", "contenu": "Contenu"}')

    def test_historique_actions(self):
        doc = Document("Rapport", "Contenu")
        self.assertEqual(doc.actions(), [])
        with redirect_stdout(io.StringIO()):
            doc.sauvegarder()
        self.assertEqual(len(doc.actions()), 1)
        self.assertEqual(doc.actions()[0][1], "sauvegarde")

    def test_validable_abstrait(self):
        with self.assertRaises(TypeError):
            Validable()


if __name__ == "__main__":
    unittest.main()
