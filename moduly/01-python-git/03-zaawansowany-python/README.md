# Generatory, dekoratory, typing i async

Moduł 1: Python i Git (szybka powtórka) · około 135 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Generatory (~30 min)

`czytaj_partiami(iterowalne, rozmiar)` zwraca kolejne listy po `rozmiar` elementów (ostatnia może być krótsza) i działa leniwie, także na nieskończonym generatorze.

Materiały:
- [Generatory](https://docs.python.org/3/howto/functional.html#generators)
- [itertools.islice](https://docs.python.org/3/library/itertools.html#itertools.islice)

## Zadanie 2: Dekoratory (~35 min)

`@mierz_czas` zapisuje czas ostatniego wywołania w `funkcja.ostatni_czas` i zachowuje `__name__`. `@ponawiaj(proby=3, wyjatki=(ValueError,))` ponawia wywołanie przy podanych wyjątkach, a po ostatniej próbie przepuszcza wyjątek dalej.

Materiały:
- [functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps)
- [Real Python: Primer on Decorators](https://realpython.com/primer-on-python-decorators/)

## Zadanie 3: Context manager (~15 min)

`stoper()` jako context manager (`contextlib.contextmanager`) zwraca obiekt, który po wyjściu z bloku `with` ma atrybut `sekundy`.

Materiały:
- [contextlib](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager)

## Zadanie 4: Async z limitem współbieżności (~40 min)

`async def wykonaj_rownolegle(zadania, limit)` dostaje listę bezargumentowych funkcji async, uruchamia naraz najwyżej `limit` z nich (asyncio.Semaphore) i zwraca wyniki w kolejności wejścia. Ten wzorzec przyda się przy równoległych zapytaniach do LLM.

Materiały:
- [asyncio: Tasks](https://docs.python.org/3/library/asyncio-task.html)
- [Semaphore](https://docs.python.org/3/library/asyncio-sync.html#asyncio.Semaphore)

## Zadanie 5: Typy i testy (~15 min)

Dopisz pełne type hints. `uv run mypy moduly/01-python-git/03-zaawansowany-python/zadania.py` i pytest bez błędów. Commit.

Materiały:
- [typing](https://docs.python.org/3/library/typing.html)
- [mypy cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/01-python-git/03-zaawansowany-python`
- W Claude Code: `/sprawdz moduly/01-python-git/03-zaawansowany-python` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz py3` daje podpowiedź bez gotowego rozwiązania.
