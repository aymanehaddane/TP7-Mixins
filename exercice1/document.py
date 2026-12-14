from abc import ABC, abstractmethod
from datetime import datetime
import json


class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable(ABC):
    @abstractmethod
    def champs_obligatoires(self):
        pass

    def valider(self):
        for champ in self.champs_obligatoires():
            if not getattr(self, champ, None):
                raise ValueError(f"{champ.capitalize()} manquant")
        print("Validation OK")


class Serializable:
    def to_json(self):
        donnees = {k: v for k, v in vars(self).items() if not k.startswith("_")}
        return json.dumps(donnees, ensure_ascii=False)


class Historisable:
    def noter_action(self, action):
        if not hasattr(self, "_actions"):
            self._actions = []
        self._actions.append((datetime.now(), action))

    def actions(self):
        return getattr(self, "_actions", [])


class Document(Horodatable, Validable, Serializable, Historisable):
    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def champs_obligatoires(self):
        return ["titre"]

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.noter_action("sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()
    print(doc.to_json())
