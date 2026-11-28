import asyncio
import itertools
import time

import pytest
from zadania import czytaj_partiami, mierz_czas, ponawiaj, stoper, wykonaj_rownolegle


def test_czytaj_partiami():
    assert list(czytaj_partiami(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]
    assert list(czytaj_partiami([], 3)) == []
    nieskonczone = czytaj_partiami(itertools.count(), 2)
    assert next(nieskonczone) == [0, 1]
    assert next(nieskonczone) == [2, 3]


def test_mierz_czas():
    @mierz_czas
    def spij():
        time.sleep(0.05)
        return 42

    assert spij() == 42
    assert spij.__name__ == "spij"
    assert 0.04 < spij.ostatni_czas < 0.5


def test_ponawiaj_sukces_po_bledach():
    licznik = {"n": 0}

    @ponawiaj(proby=3)
    def niestabilna():
        licznik["n"] += 1
        if licznik["n"] < 3:
            raise ValueError("jeszcze nie")
        return "ok"

    assert niestabilna() == "ok"
    assert licznik["n"] == 3


def test_ponawiaj_poddaje_sie_i_nie_lapie_innych():
    licznik = {"n": 0}

    @ponawiaj(proby=2, wyjatki=(KeyError,))
    def zawsze_zle():
        licznik["n"] += 1
        raise KeyError("x")

    with pytest.raises(KeyError):
        zawsze_zle()
    assert licznik["n"] == 2

    @ponawiaj(proby=5)
    def inny_blad():
        raise TypeError

    with pytest.raises(TypeError):
        inny_blad()


def test_stoper():
    with stoper() as s:
        time.sleep(0.05)
    assert 0.04 < s.sekundy < 0.5


def test_wykonaj_rownolegle_limit_i_kolejnosc():
    aktywne = {"teraz": 0, "max": 0}

    def zrob(i):
        async def zadanie():
            aktywne["teraz"] += 1
            aktywne["max"] = max(aktywne["max"], aktywne["teraz"])
            await asyncio.sleep(0.02 * (5 - i % 5))
            aktywne["teraz"] -= 1
            return i * 10
        return zadanie

    wyniki = asyncio.run(wykonaj_rownolegle([zrob(i) for i in range(10)], limit=3))
    assert wyniki == [i * 10 for i in range(10)]
    assert aktywne["max"] == 3
