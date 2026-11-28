"""Lekcja np: NumPy. Bez pętli Pythona, tylko operacje wektorowe. Opisy zadań są w README.md obok."""

import numpy as np


def podobienstwo_kosinusowe(a: np.ndarray, b: np.ndarray) -> float:
    raise NotImplementedError


def macierz_podobienstw(X: np.ndarray) -> np.ndarray:
    """Macierz n×n podobieństw kosinusowych między wierszami X."""
    raise NotImplementedError


def top_k_podobnych(X: np.ndarray, i: int, k: int) -> list[int]:
    """Indeksy k wierszy najbardziej podobnych do wiersza i (bez i), malejąco."""
    raise NotImplementedError


def normalizuj_wiersze(X: np.ndarray) -> np.ndarray:
    raise NotImplementedError


def standaryzuj_kolumny(X: np.ndarray) -> np.ndarray:
    raise NotImplementedError


def softmax(x: np.ndarray) -> np.ndarray:
    """Softmax po ostatniej osi, stabilny numerycznie."""
    raise NotImplementedError
