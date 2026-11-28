"""Lekcja py3: generatory, dekoratory, context managery i async. Opisy zadań są w README.md obok."""


def czytaj_partiami(iterowalne, rozmiar):
    """Leniwie zwraca listy po `rozmiar` elementów."""
    raise NotImplementedError


def mierz_czas(funkcja):
    """Dekorator: po każdym wywołaniu ustawia atrybut `ostatni_czas` (sekundy) na opakowanej funkcji."""
    raise NotImplementedError


def ponawiaj(proby=3, wyjatki=(ValueError,)):
    """Fabryka dekoratora: ponawia wywołanie przy podanych wyjątkach, najwyżej `proby` razy."""
    raise NotImplementedError


def stoper():
    """Context manager: `with stoper() as s: ...`, potem `s.sekundy`."""
    raise NotImplementedError


async def wykonaj_rownolegle(zadania, limit):
    """Uruchamia funkcje async z listy, najwyżej `limit` naraz, wyniki w kolejności wejścia."""
    raise NotImplementedError
