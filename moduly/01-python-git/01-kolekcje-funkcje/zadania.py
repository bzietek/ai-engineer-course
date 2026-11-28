"""Lekcja py1: kolekcje i funkcje. Opisy zadań są w README.md obok."""


def policz_slowa(tekst: str) -> dict[str, int]:
    """'Ala ma kota, a kot ma Alę.' -> {'ala': 1, 'ma': 2, 'kota': 1, 'a': 1, 'kot': 1, 'alę': 1}"""
    raise NotImplementedError


def top_n(liczniki: dict[str, int], n: int) -> list[tuple[str, int]]:
    """n najczęstszych par (słowo, liczba), malejąco; przy remisie alfabetycznie."""
    raise NotImplementedError


def splaszcz(listy: list[list]) -> list:
    """[[1, 2], [3], []] -> [1, 2, 3]"""
    raise NotImplementedError


def grupuj_po(rekordy: list[dict], klucz: str) -> dict[object, list[dict]]:
    """Grupuje rekordy po wartości pola `klucz`. Rekordy bez tego pola pomija."""
    raise NotImplementedError


def odwroc_slownik(d: dict) -> dict:
    """{'a': 1, 'b': 2, 'c': 1} -> {1: ['a', 'c'], 2: 'b'}

    Wartość występująca raz daje pojedynczy klucz, powtórzona daje listę kluczy w kolejności wystąpienia.
    """
    raise NotImplementedError


def unikalne_w_kolejnosci(seq: list) -> list:
    """[3, 1, 3, 2, 1] -> [3, 1, 2]"""
    raise NotImplementedError
