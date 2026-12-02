"""Lekcja py1: kolekcje i funkcje. Opisy zadań są w README.md obok."""

import string
from collections import Counter


def policz_slowa(tekst: str) -> dict[str, int]:
    """'Ala ma kota, a kot ma Alę.' -> {'ala': 1, 'ma': 2, 'kota': 1, 'a': 1, 'kot': 1, 'alę': 1}"""
    return Counter(("".join(znak for znak in tekst if znak not in string.punctuation)).lower().split())


def top_n(liczniki: dict[str, int], n: int) -> list[tuple[str, int]]:
    """n najczęstszych par (słowo, liczba), malejąco; przy remisie alfabetycznie."""
    liczniki = sorted(liczniki.items(), key=lambda p: (-p[1], p[0]))
    return liczniki[:n]


def splaszcz(listy: list[list]) -> list:
    """[[1, 2], [3], []] -> [1, 2, 3]"""
    return [x for n in listy for x in n]


def grupuj_po(rekordy: list[dict], klucz: str) -> dict[object, list[dict]]:
    wynik = {}

    for rekord in rekordy:
        if klucz in rekord:
            if rekord[klucz] in wynik:
                wynik[rekord[klucz]].append(rekord)
            else:
                wynik[rekord[klucz]] = [rekord]
    return wynik


def odwroc_slownik(d: dict) -> dict:
    """{'a': 1, 'b': 2, 'c': 1} -> {1: ['a', 'c'], 2: 'b'}

    Wartość występująca raz daje pojedynczy klucz, powtórzona daje listę kluczy w kolejności wystąpienia.
    """
    wynik = {}
    for key, value in d.items():
        if value not in wynik:
            wynik[value] = key
        elif value in wynik and isinstance(wynik[value], str):
            wynik[value] = [wynik[value], key]
        else:
            wynik[value].append(key)

    return wynik


def unikalne_w_kolejnosci(seq: list) -> list:
    """[3, 1, 3, 2, 1] -> [3, 1, 2]"""
    return list(dict.fromkeys(seq))
