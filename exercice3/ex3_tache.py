from datetime import datetime
import copy

# --- Mixins ---
class ValidationMixin:
    def valider_titre(self):
        if not getattr(self, "titre", None):
            raise ValueError("Le titre ne peut pas être vide")


class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_version(self, ancien_contenu):
        self.historique.append((datetime.now(), ancien_contenu))


class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()} : {message}")


# --- Classe principale ---
class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self)
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        self.valider_titre()
        self.journaliser(f"Tâche créée : {self.titre}")

    def mettre_a_jour(self, nouvelle_description):
        self.valider_titre()
        self.enregistrer_version(copy.deepcopy(self.description))
        self.description = nouvelle_description
        self.journaliser(f"Tâche mise à jour : {self.titre}")

    def afficher_historique(self):
        print("\n=== Historique des versions ===")
        for date, ancien in self.historique:
            print(f"- {date} → {ancien}")


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    t = Tache("Rédiger rapport", "Première version")
    t.mettre_a_jour("Version révisée")
    t.mettre_a_jour("Version finale")
    t.afficher_historique()
