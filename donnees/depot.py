class DepotMemoire:
    def __init__(self):
        self.reservations = []

    def lister(self, salle):
        return [r for r in self.reservations if r.salle == salle]

    def ajouter(self, reservation):
        self.reservations.append(reservation)

    def supprimer(self, reservation):
        self.reservations.remove(reservation)
