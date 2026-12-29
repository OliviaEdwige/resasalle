import pytest

from donnees.depot import DepotMemoire
from metier.reservation import (ConflitCreneau, DureeInvalide, Reservation,
                                ServiceReservation)


@pytest.fixture
def service():
    return ServiceReservation(DepotMemoire())


def test_creneau_libre_est_enregistre(service):
    service.reserver(Reservation("B12", "lundi", 8, 10))
    assert len(service.depot.lister("B12")) == 1


def test_creneau_occupe_est_refuse(service):
    service.reserver(Reservation("B12", "lundi", 8, 10))
    with pytest.raises(ConflitCreneau):
        service.reserver(Reservation("B12", "lundi", 9, 11))
    assert len(service.depot.lister("B12")) == 1


@pytest.mark.parametrize("fin", [9, 10, 12])
def test_duree_valide_est_acceptee(service, fin):
    service.reserver(Reservation("B12", "lundi", 8, fin))
    assert len(service.depot.lister("B12")) == 1


@pytest.mark.parametrize("fin", [8, 13])
def test_duree_invalide_est_refusee(service, fin):
    with pytest.raises(DureeInvalide):
        service.reserver(Reservation("B12", "lundi", 8, fin))
    assert service.depot.lister("B12") == []


from metier.reservation import ReservationInconnue


class NotificateurEspion:
    def __init__(self):
        self.envois = []

    def confirmer(self, reservation, courriel):
        self.envois.append((reservation.salle, courriel))


def test_une_confirmation_est_envoyee():
    espion = NotificateurEspion()
    service = ServiceReservation(DepotMemoire(), espion)
    service.reserver(Reservation("B12", "lundi", 8, 10), "a@example.com")
    assert espion.envois == [("B12", "a@example.com")]


def test_annulation_retire_la_reservation(service):
    reservation = Reservation("B12", "lundi", 8, 10)
    service.reserver(reservation)
    service.annuler(reservation)
    assert service.depot.lister("B12") == []


def test_annulation_inconnue_refusee(service):
    with pytest.raises(ReservationInconnue):
        service.annuler(Reservation("B12", "lundi", 8, 10))
