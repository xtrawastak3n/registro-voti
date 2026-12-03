import pytest

from registro.voti import media, voto_valido


def test_media_semplice():
    assert media([6, 8, 10]) == 8


def test_media_arrotondata():
    assert media([7, 8, 8]) == 7.67


def test_media_lista_vuota():
    with pytest.raises(ValueError):
        media([])


def test_voto_valido_dentro():
    assert voto_valido(7) is True


def test_voto_valido_estremi():
    assert voto_valido(1) is True
    assert voto_valido(10) is True


def test_voto_valido_fuori():
    assert voto_valido(0) is False
    assert voto_valido(11) is False
