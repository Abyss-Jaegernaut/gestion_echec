from controllers.joueur_controller import JoueurController
from controllers.tournois_controller import TournoisController
from services.gestion_donnees import GestionDonnees


class MenuView:
    """Vue principale du menu de l'application.

    Fournit l'interface texte et délègue la logique aux controllers.
    """

    def __init__(self):
        self.joueur_controller = JoueurController()
        self.tournois_controller = TournoisController()
        self.db = GestionDonnees()
        self._charger_donnees()

    def afficher_menu_principal(self):
        """Boucle principale affichant le menu et traitant les choix."""
        while True:
            self._afficher_entete()
            choix = input("Choisissez une option : ")
            if choix == "1":
                self.tournois_controller.creer_tournoi()
            elif choix == "2":
                self.joueur_controller.ajouter_joueur()
            elif choix == "3":
                self._lancer_dernier_tournoi_si_disponible()
            elif choix == "4":
                self._afficher_rapports()
            elif choix == "5":
                self.joueur_controller.modifier_classement()
            elif choix == "6":
                self._menu_sauvegarde()
            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Option non valide, veuillez réessayer.")

    def _afficher_entete(self):
        print("\n======== GESTION DE TOURNOI D'ÉCHECS ========")
        print("1. Créer un tournoi")
        print("2. Ajouter un joueur")
        print("3. Lancer un tour (s'il y a 8 joueurs dans le tournoi)")
        print("4. Voir les rapports")
        print("5. Modifier le classement d'un joueur")
        print("6. Sauvegarder")
        print("0. Quitter")

    def _lancer_dernier_tournoi_si_disponible(self):
        """Associe les joueurs au dernier tournoi puis lance un tour."""
        if not self.tournois_controller.tournois:
            print("Aucun tournoi n'a encore été créé.")
            return

        tournoi = self.tournois_controller.tournois[-1]

        if not tournoi.joueurs and self.joueur_controller.joueurs:
            tournoi.joueurs = self.joueur_controller.joueurs.copy()
            print(f"{len(tournoi.joueurs)} joueur(s) associé(s) au tournoi.")

        self.tournois_controller.lancer_tour(tournoi)

    def _afficher_rapports(self):
        """Affiche les rapports disponibles (joueurs / tournois / matchs)."""
        print("\n====== RAPPORTS ======")
        print("1. Liste des joueurs par ordre alphabétique")
        print("2. Liste des joueurs par classement")
        print("3. Liste des joueurs du dernier tournoi (A-Z)")
        print("4. Liste des joueurs du dernier tournoi (par classement)")
        print("5. Liste de tous les tournois")
        print("6. Liste de tous les tours du dernier tournoi")
        print("7. Liste de tous les matchs du dernier tournoi")
        print("0. Retour")
        sub = input("Choix: ")

        actions = {
            "1": lambda: self._print_joueurs(self.db.joueurs_par_ordre_alpha()),
            "2": lambda: self._print_joueurs(self.db.joueurs_par_classement_desc()),
            "5": lambda: [print(f"- {t}") for t in self.db.lister_tournois()],
            "0": lambda: None,
        }

        if sub in actions:
            actions[sub]()
            return

        if sub in ("3", "4", "6", "7"):
            if not self.tournois_controller.tournois:
                print("Aucun tournoi en mémoire.")
                return

            tournoi = self.tournois_controller.tournois[-1]
            self._handle_tournoi_choice(sub, tournoi)
            return

        print("Option non valide.")

    def _handle_tournoi_choice(self, sub, tournoi):
        """Gère les choix de rapports relatifs au dernier tournoi."""
        mapping = {
            "3": lambda: self._print_joueurs(
                sorted(tournoi.joueurs, key=lambda x: (x.nom.lower(), x.prenom.lower()))
            ),
            "4": lambda: self._print_joueurs(
                sorted(tournoi.joueurs, key=lambda x: x.classement, reverse=True)
            ),
            "6": lambda: self._print_tours(tournoi),
            "7": lambda: self._print_matchs(tournoi),
        }

        action = mapping.get(sub)
        if action:
            action()
        else:
            print("Option non valide.")

    def _menu_sauvegarde(self):
        print("\n1. Sauvegarder joueurs")
        print("2. Sauvegarder tournois")
        print("3. Sauvegarder joueurs et tournois")
        sub = input("Choix: ")
        if sub == "1":
            self.joueur_controller.sauvegarder_joueurs()
        elif sub == "2":
            self.tournois_controller.sauvegarder_tournois()
        elif sub == "3":
            self.joueur_controller.sauvegarder_joueurs()
            self.tournois_controller.sauvegarder_tournois()
            print("Joueurs et tournois sauvegardés.")
        else:
            print("Option non valide.")

    def _charger_donnees(self):
        try:
            self.joueur_controller.charger_joueurs()
            self.tournois_controller.charger_tournois()
            print(
                f"{len(self.joueur_controller.joueurs)} joueur(s) et "
                f"{len(self.tournois_controller.tournois)} tournoi(s) "
                "chargé(s) automatiquement."
            )
        except Exception as exc:
            print(f"Aucune donnée existante trouvée ou erreur de chargement: {exc}")

    def _print_joueurs(self, joueurs):
        for joueur in joueurs:
            print(
                f"- {joueur.prenom} {joueur.nom} (classement {joueur.classement})"
            )

    def _print_tours(self, tournoi):
        if not tournoi.liste_tours:
            print("Aucun tour joué.")
            return
        for tour in tournoi.liste_tours:
            print(f"- {tour.nom}")

    def _print_matchs(self, tournoi):
        if not tournoi.liste_tours:
            print("Aucun match joué.")
            return
        for tour in tournoi.liste_tours:
            print(f"-- {tour.nom}")
            for match in tour.liste_matchs:
                print(
                    (
                        f"   {match.joueur1.prenom} {match.joueur1.nom} "
                        f"({match.score1}) vs {match.joueur2.prenom} "
                        f"{match.joueur2.nom} ({match.score2})"
                    )
                )
