from models.joueur import Joueur
from services.gestion_donnees import GestionDonnees


class JoueurController:

    def __init__(self):
        self.joueurs = []
        self.db = GestionDonnees()

    def ajouter_joueur(self):
        print("\n====== AJOUT D'UN NOUVEAU JOUEUR =======")
        nom = input("Nom de famille : ")
        prenom = input("Prénom : ")
        date_naissance = input("Date de naissance (JJ/MM/AAAA) : ")
        sexe = input("Sexe (M/F) : ")
        classement = input("Classement (nombre positif) : ")

        joueur = Joueur(nom, prenom, date_naissance, sexe, int(classement))
        self.joueurs.append(joueur)

        print(f"Joueur {prenom} {nom} ajouté avec succès !")

    def modifier_classement(self):
        print("\n====== MODIFIER LE CLASSEMENT D'UN JOUEUR =======")
        if not self.joueurs:
            print("Aucun joueur disponible.")
            return
        for idx, j in enumerate(self.joueurs, start=1):
            print(f"{idx}. {j.prenom} {j.nom} - classement actuel: {j.classement}")
        try:
            choix = int(input("Sélectionnez le joueur (numéro) : "))
            if choix < 1 or choix > len(self.joueurs):
                print("Sélection invalide.")
                return
            nouveau = int(input("Nouveau classement (nombre positif) : "))
        except ValueError:
            print("Entrée invalide.")
            return
        joueur = self.joueurs[choix - 1]
        joueur.classement = nouveau
        print(f"Classement de {joueur.prenom} {joueur.nom} mis à jour à {nouveau}.")

    def joueurs_tries_alphabet(self):
        return sorted(self.joueurs, key=lambda j: (j.nom.lower(), j.prenom.lower()))

    def joueurs_tries_classement(self):
        return sorted(self.joueurs, key=lambda j: j.classement, reverse=True)

    def sauvegarder_joueurs(self):
        self.db.sauvegarder_joueurs(self.joueurs)
        print("Joueurs sauvegardés avec succès !")

    def charger_joueurs(self):
        self.joueurs = self.db.charger_joueurs()
        print(f"{len(self.joueurs)} joueur(s) chargé(s) depuis la base.")
