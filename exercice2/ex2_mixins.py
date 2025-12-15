import json
from datetime import datetime

# --- Mixins ---
class Serializable:
    def to_json(self):
        # On ignore 'historique' pour éviter la récursion
        data = {k: v for k, v in self.__dict__.items() if k != "historique"}
        return json.dumps(data, ensure_ascii=False, indent=4)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        # Sauvegarder l'état actuel (id + description)
        self.historique.append((datetime.now(), {"id": self.id, "description": self.description}))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


# --- Classe principale ---
class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())
