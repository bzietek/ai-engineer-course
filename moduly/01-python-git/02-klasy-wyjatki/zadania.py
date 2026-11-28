"""Lekcja py2: klasy, dataclasses i wyjątki. Opisy zadań są w README.md obok."""

from decimal import Decimal


class BrakProduktuError(Exception):
    """Rzucany, gdy usuwamy produkt, którego nie ma w koszyku."""


# Zadanie 1: zdefiniuj tutaj @dataclass Produkt(nazwa: str, cena: Decimal, ilosc: int = 1)


class Koszyk:
    def dodaj(self, produkt) -> None:
        """Dodaje produkt. Ten sam produkt (ta sama nazwa) zwiększa ilość."""
        raise NotImplementedError

    def usun(self, nazwa: str) -> None:
        """Usuwa produkt w całości. Rzuca BrakProduktuError, jeśli go nie ma."""
        raise NotImplementedError

    def suma(self, rabat=None) -> Decimal:
        """Suma cena × ilość, po zastosowaniu rabatu (zadanie 2)."""
        raise NotImplementedError

    def __len__(self) -> int:
        """Liczba sztuk wszystkich produktów."""
        raise NotImplementedError


# Zadanie 2: abstrakcyjna klasa Rabat z metodą zastosuj(kwota) -> Decimal
# oraz RabatProcentowy(procent) i RabatKwotowy(kwota)
