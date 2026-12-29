from donnees.depot import DepotMemoire
from metier.reservation import ConflitCreneau, Reservation, ServiceReservation


def main():
    service = ServiceReservation(DepotMemoire())
    for debut, fin in [(8, 10), (9, 11), (10, 12)]:
        try:
            service.reserver(Reservation("B12", "lundi", debut, fin))
            print(f"B12 lundi {debut}h-{fin}h : réservée")
        except ConflitCreneau:
            print(f"B12 lundi {debut}h-{fin}h : refusée (créneau occupé)")


if __name__ == "__main__":
    main()
