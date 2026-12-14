from datetime import datetime


class ValidationMixin:
    def valider_titre(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre est obligatoire")


class HistoriqueMixin:
    def enregistrer_version(self, description):
        if not hasattr(self, "historique"):
            self.historique = []
        self.historique.append((datetime.now(), description))


class JournalisationMixin:
    def journaliser(self, message):
        print(f"[{datetime.now()}] {message}")


class Tâche(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        self.titre = titre
        self.valider_titre()
        self.description = description
        self.date_creation = datetime.now()
        self.historique = []
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.valider_titre()
        self.enregistrer_version(self.description)
        self.description = description
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")

    def afficher_historique(self):
        for date, ancienne_description in self.historique:
            print(f"{date} : {ancienne_description}")


if __name__ == "__main__":
    t = Tâche("Rapport", "Version 1")
    t.mettre_a_jour("Version 2")
    t.mettre_a_jour("Version 3")
    t.afficher_historique()
