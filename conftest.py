"""Każda lekcja ma własny plik zadania.py. Przed zebraniem testów z danego folderu
dodajemy ten folder do sys.path i wyrzucamy z pamięci moduł `zadania` z poprzedniej lekcji."""

import sys

import pytest


def pytest_collectstart(collector):
    if isinstance(collector, pytest.Module):
        folder = str(collector.path.parent)
        sys.modules.pop("zadania", None)
        if folder in sys.path:
            sys.path.remove(folder)
        sys.path.insert(0, folder)
