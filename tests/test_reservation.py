import pytest

from metier.reservation import Reservation


@pytest.mark.parametrize("debut, fin, attendu", [
    (6, 8, False),    # finit quand l'autre commence
    (7, 9, True),     # déborde au début
    (8, 10, True),    # identique
    (9, 10, True),    # contenu
    (9, 12, True),    # déborde à la fin
    (10, 12, False),  # commence quand l'autre finit
])
def test_chevauchement(debut, fin, attendu):
    reference = Reservation("B12", "lundi", 8, 10)
    autre = Reservation("B12", "lundi", debut, fin)
    assert reference.chevauche(autre) is attendu


@pytest.mark.parametrize("salle, jour", [("A1", "lundi"), ("B12", "mardi")])
def test_autre_salle_ou_autre_jour(salle, jour):
    reference = Reservation("B12", "lundi", 8, 10)
    autre = Reservation(salle, jour, 8, 10)
    assert reference.chevauche(autre) is False
