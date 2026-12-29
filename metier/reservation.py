from dataclasses import dataclass


class ConflitCreneau(Exception):
    pass


class ReservationInconnue(Exception):
    pass


@dataclass(frozen=True)
class Reservation:
    salle: str
    jour: str
    debut: int
    fin: int

    def chevauche(self, autre):
        return (self.salle == autre.salle and self.jour == autre.jour
                and self.debut < autre.fin and autre.debut < self.fin)


class ServiceReservation:
    def __init__(self, depot, notificateur=None):
        self.depot = depot
        self.notificateur = notificateur

    def reserver(self, nouvelle, courriel=None):
        for existante in self.depot.lister(nouvelle.salle):
            if existante.chevauche(nouvelle):
                raise ConflitCreneau(nouvelle.salle)
        self.depot.ajouter(nouvelle)
        if self.notificateur and courriel:
            self.notificateur.confirmer(nouvelle, courriel)

    def annuler(self, reservation):
        if reservation not in self.depot.lister(reservation.salle):
            raise ReservationInconnue(f"Aucune réservation : {reservation}")
        self.depot.supprimer(reservation)
