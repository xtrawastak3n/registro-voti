"""Gestione dei voti scolastici."""


def media(voti):
    """Media aritmetica arrotondata a 2 decimali."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return round(sum(voti) / len(voti), 2)


def voto_valido(v):
    """True se il voto è tra 1 e 10 compresi."""
    return 1 <= v <= 10


def esito(voti):
    """'Promosso' se la media è almeno 6, altrimenti 'Insufficiente'."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    if sum(voti) / len(voti) >= 6:
        return "Promosso"
    return "Insufficiente"


def voto_massimo(voti):
    """Voto più alto della lista."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return max(voti)


def voto_minimo(voti):
    """Voto più basso della lista."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return min(voti)
