PENALITE_PAR_JOUR = 2
RETARD_MAX_JOURS = 3


def note_finale(note, jours):
    if note < 0 or note > 20:
        raise ValueError("note hors de 0-20")
    if jours < 0:
        raise ValueError("retard négatif")
    if jours > RETARD_MAX_JOURS:
        return 0
    return max(0, note - PENALITE_PAR_JOUR * jours)
