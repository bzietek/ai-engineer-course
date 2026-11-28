# Klasy, dataclasses i wyjątki

Moduł 1: Python i Git (szybka powtórka) · około 95 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Koszyk zakupowy (~45 min)

W `zadania.py`: `@dataclass Produkt(nazwa, cena: Decimal, ilosc=1)`, wyjątek `BrakProduktuError` i klasa `Koszyk` z metodami `dodaj(produkt)` (ten sam produkt zwiększa ilość), `usun(nazwa)` (rzuca `BrakProduktuError`), `suma()` oraz `__len__` zwracającym liczbę sztuk.

Materiały:
- [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Własne wyjątki](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions)
- [Decimal](https://docs.python.org/3/library/decimal.html)

## Zadanie 2: Rabaty z klasą abstrakcyjną (~35 min)

Klasa abstrakcyjna `Rabat` z metodą `zastosuj(kwota)`, implementacje `RabatProcentowy(procent)` i `RabatKwotowy(kwota)` (wynik nie spada poniżej 0). `Koszyk.suma(rabat=None)` uwzględnia rabat.

Materiały:
- [abc](https://docs.python.org/3/library/abc.html)

## Zadanie 3: Testy, ruff i commit (~15 min)

`uv run pytest moduly/01-python-git/02-klasy-wyjatki` i `uv run ruff check .` bez błędów. Commit.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/01-python-git/02-klasy-wyjatki`
- W Claude Code: `/sprawdz moduly/01-python-git/02-klasy-wyjatki` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz py2` daje podpowiedź bez gotowego rozwiązania.
