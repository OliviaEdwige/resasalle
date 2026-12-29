from dataclasses import dataclass

DUREE_MIN_HEURES = 1
DUREE_MAX_HEURES = 4


class ConflitCreneau(Exception):
    pass


class DureeInvalide(Exception):
    pass


class ReservationInconnue(Exception):
    pass


@dataclass(frozen=True)
class Reservation:
    salle: str
    jour: str
    debut: int
    fin: int

    def duree(self):
        return self.fin - self.debut

    def chevauche(self, autre):
        return (self.salle == autre.salle and self.jour == autre.jour
                and self.debut < autre.fin and autre.debut < self.fin)


class ServiceReservation:
    def __init__(self, depot, notificateur=None):
        self.depot = depot
        self.notificateur = notificateur

    def reserver(self, nouvelle, courriel=None):
        if not DUREE_MIN_HEURES <= nouvelle.duree() <= DUREE_MAX_HEURES:
            raise DureeInvalide(f"durée refusée : {nouvelle.duree()} h")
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
