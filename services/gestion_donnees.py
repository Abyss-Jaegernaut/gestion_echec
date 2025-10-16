from tinydb import TinyDB, Query


class GestionDonnees:
    """Accès aux données persisted via TinyDB."""

    def __init__(self, chemin_db: str = "db.json") -> None:
        self.db = TinyDB(chemin_db)
        self.table_joueurs = self.db.table("joueurs")
        self.table_tournois = self.db.table("tournois")

    def sauvegarder_joueurs(self, joueurs):

        self.table_joueurs.truncate()
        joueurs_serialises = [
            {
                "nom": j.nom,
                "prenom": j.prenom,
                "date_naissance": j.date_naissance,
                "sexe": j.sexe,
                "classement": j.classement,
            }
            for j in joueurs
        ]
        self.table_joueurs.insert_multiple(joueurs_serialises)

    def charger_joueurs(self):
        donnees = self.table_joueurs.all()
        from models.joueur import Joueur

        return [Joueur(**j_data) for j_data in donnees]

    def joueurs_par_ordre_alpha(self):
        donnees = self.table_joueurs.all()
        donnees = sorted(donnees, key=self._key_nom_prenom)
        from models.joueur import Joueur

        return [Joueur(**d) for d in donnees]

    def joueurs_par_classement_desc(self):
        donnees = self.table_joueurs.all()
        donnees = sorted(donnees, key=lambda d: d.get("classement", 0), reverse=True)
        from models.joueur import Joueur

        return [Joueur(**d) for d in donnees]

    def joueurs_filtre_par_sexe(self, sexe: str):

        donnees = self.table_joueurs.search(Query().sexe == sexe)
        from models.joueur import Joueur

        return [
            Joueur(**d)
            for d in sorted(
                donnees,
                key=self._key_nom_prenom,
            )
        ]

    def joueurs_nom_commence_par(self, prefixe: str):
        donnees = self.table_joueurs.all()
        filtres = [
            d
            for d in donnees
            if str(d.get("nom", "")).lower().startswith(prefixe.lower())
        ]
        from models.joueur import Joueur

        return [
            Joueur(**d)
            for d in sorted(
                filtres,
                key=self._key_nom_prenom,
            )
        ]

    def sauvegarder_tournois(self, tournois):
        self.table_tournois.truncate()
        tournois_serialises = [
            {
                "nom": t.nom,
                "lieu": t.lieu,
                "date": t.date,
                "controle_temps": t.controle_temps,
                "description": t.description,
                "nb_tours": t.nb_tours,
            }
            for t in tournois
        ]
        self.table_tournois.insert_multiple(tournois_serialises)

    def charger_tournois(self):
        donnees = self.table_tournois.all()
        from models.tournois import Tournois

        return [Tournois(**t_data) for t_data in donnees]

    def lister_tournois(self):
        donnees = self.table_tournois.all()
        from models.tournois import Tournois

        return [Tournois(**d) for d in donnees]

    @staticmethod
    def _key_nom_prenom(d: dict):

        return d.get("nom", "").lower(), d.get("prenom", "").lower()
