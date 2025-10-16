class Tournois:

    def __init__(self, nom, lieu, date=None, controle_temps=None, description=None,
                 nb_tours=4, dates=None):
        self.nom = nom
        self.lieu = lieu
        if dates:
            self.dates = list(dates)
        elif date:
            self.dates = [date]
        else:
            self.dates = []

        self.date = self.dates[0] if self.dates else None
        self.controle_temps = controle_temps
        self.description = description
        self.nb_tours = nb_tours
        self.joueurs = []
        self.liste_tours = []

    def __str__(self):
        if self.dates:
            if len(self.dates) == 1:
                date_str = self.dates[0]
            else:
                date_str = f"{self.dates[0]} -> {self.dates[-1]}"
        else:
            date_str = "date non définie"
        return f"Tournoi {self.nom} à {self.lieu} ({self.controle_temps}) - {date_str}"
