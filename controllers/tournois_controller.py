"""Controllers for tournament-related operations."""

from models.tournois import Tournois
from services.gestion_donnees import GestionDonnees
from controllers.pair_controller import PairController
from models.tour import Tour


class TournoisController:

    def __init__(self):
        self.tournois = []
        self.db = GestionDonnees()

    def creer_tournoi(self):
        print("\n======= CRÉATION D'UN NOUVEAU TOURNOI =======")
        nom = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        # permettre la saisie de plusieurs dates (tournoi multi-jours)
        print(
            "Saisir les dates du tournoi (JJ/MM/AAAA). "
            "Laisser vide pour terminer :"
        )
        dates = []
        while True:
            d = input("Date (laisser vide pour terminer) : ")
            if not d:
                break
            dates.append(d)
        # compatibilité : si aucune date saisie, demander une date unique
        if not dates:
            date = input("Date (JJ/MM/AAAA) : ")
            dates = [date] if date else []
        controle_temps = input("Contrôle du temps (bullet / blitz / rapide) : ")
        description = input("Description : ")

        tournoi = Tournois(
            nom,
            lieu,
            date=None,
            controle_temps=controle_temps,
            description=description,
            dates=dates,
        )
        self.tournois.append(tournoi)

        print(f"Tournoi '{nom}' créé avec succès !")

    def sauvegarder_tournois(self):
        self.db.sauvegarder_tournois(self.tournois)
        print("Tournois sauvegardés avec succès !")

    def charger_tournois(self):
        self.tournois = self.db.charger_tournois()
        print(f"{len(self.tournois)} tournoi(s) chargé(s) depuis la base.")

    def lancer_tour(self, tournoi):
        if len(tournoi.joueurs) != 8:
            print("Le tournoi doit contenir exactement 8 joueurs.")
            return

        print("\n====== LANCEMENT DU PREMIER TOUR ======")
        pair_controller = PairController()
        matchs = pair_controller.generer_paires_premier_tour(tournoi.joueurs)

        tour = Tour("Round 1")
        tour.liste_matchs = matchs

        print("\nSaisie des résultats :")
        for match in matchs:
            print(
                f"{match.joueur1.prenom} {match.joueur1.nom} vs "
                f"{match.joueur2.prenom} {match.joueur2.nom}"
            )
            try:
                match.score1 = float(input(f"Score de {match.joueur1.prenom} : "))
                match.score2 = float(input(f"Score de {match.joueur2.prenom} : "))
            except ValueError:
                print(
                    "Entrée invalide. Les scores doivent être des nombres "
                    "(0, 0.5 ou 1)."
                )
                return

        tournoi.liste_tours.append(tour)
        print("\nPremier tour terminé et ajouté au tournoi.")
        print("\n=== Résultats du tour ===")
        for m in tour.liste_matchs:
            print(
                f"- {m.joueur1.prenom} {m.joueur1.nom} {m.score1} : "
                f"{m.joueur2.prenom} {m.joueur2.nom} {m.score2}"
            )

        points = {j: 0 for j in tournoi.joueurs}
        for m in tour.liste_matchs:
            points[m.joueur1] += m.score1
            points[m.joueur2] += m.score2

        classement = sorted(points.items(), key=lambda kv: kv[1], reverse=True)
        print("\n===== Classement provisoire du tournoi =====")
        rang = 1
        for joueur, pts in classement:
            print(f"{rang}. {joueur.prenom} {joueur.nom} - {pts} pt(s)")
            rang += 1
