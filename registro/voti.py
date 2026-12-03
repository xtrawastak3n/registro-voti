"""Gestione dei voti scolastici."""


def media(voti):
    """Media aritmetica arrotondata a 2 decimali."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return round(sum(voti) / len(voti), 2)


def voto_valido(v):
    """True se il voto è tra 1 e 10 compresi."""
    return 1 <= v <= 10
