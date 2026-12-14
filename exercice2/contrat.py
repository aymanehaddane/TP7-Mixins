from datetime import datetime
import json


class Serializable:
    def to_json(self):
        donnees = {champ: getattr(self, champ) for champ in self.champs}
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        self.historique.append((datetime.now(), self.__dict__.copy()))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Contrat(Serializable, Historisable, Journalisable):
    champs = ("id", "description")

    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())
