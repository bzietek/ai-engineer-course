# Kolekcje i funkcje

Moduł 1: Python i Git (szybka powtórka) · około 90 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Funkcje na słownikach (~40 min)

W `zadania.py` uzupełnij: `policz_slowa(tekst)` zwraca słownik słowo → liczba wystąpień (małe litery, bez interpunkcji); `top_n(liczniki, n)` zwraca n par (słowo, liczba) malejąco, a przy remisie alfabetycznie; `splaszcz(listy)` spłaszcza listę list o jeden poziom.

Materiały:
- [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)
- [sorted i key](https://docs.python.org/3/howto/sorting.html)

## Zadanie 2: Grupowanie (~15 min)

`grupuj_po(rekordy, klucz)` grupuje listę słowników po wartości klucza i pomija rekordy bez tego klucza.

Materiały:
- [dict.setdefault](https://docs.python.org/3/library/stdtypes.html#dict.setdefault)
- [defaultdict](https://docs.python.org/3/library/collections.html#collections.defaultdict)

## Zadanie 3: Odwracanie i unikalne (~25 min)

`odwroc_slownik(d)` zamienia klucze z wartościami, a przy powtórzonych wartościach zbiera klucze w listę; `unikalne_w_kolejnosci(seq)` usuwa duplikaty, zachowując kolejność. Podpowiedź do drugiej: słowniki pamiętają kolejność wstawiania.

Materiały:
- [List comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [dict.fromkeys](https://docs.python.org/3/library/stdtypes.html#dict.fromkeys)

## Zadanie 4: Wszystkie testy zielone (~10 min)

W katalogu głównym repo uruchom `uv run pytest moduly/01-python-git/01-kolekcje-funkcje`. Wszystkie testy muszą przejść.

Materiały:
- [uv: pierwsze kroki](https://docs.astral.sh/uv/getting-started/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/01-python-git/01-kolekcje-funkcje`
- W Claude Code: `/sprawdz moduly/01-python-git/01-kolekcje-funkcje` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz py1` daje podpowiedź bez gotowego rozwiązania.
