import pytest

from notes import note_finale


@pytest.mark.parametrize("note, jours, attendu", [
    (14, 0, 14),
    (14, 1, 12),
    (14, 3, 8),
    (14, 4, 0),
    (0, 0, 0),
    (20, 0, 20),
    (3, 2, 0),
])
def test_note_finale(note, jours, attendu):
    assert note_finale(note, jours) == attendu


@pytest.mark.parametrize("note, jours", [(14, -1), (-1, 0), (21, 0)])
def test_entree_invalide_refusee(note, jours):
    with pytest.raises(ValueError):
        note_finale(note, jours)
