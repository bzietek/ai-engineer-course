import numpy as np
from zadania import (
    macierz_podobienstw,
    normalizuj_wiersze,
    podobienstwo_kosinusowe,
    softmax,
    standaryzuj_kolumny,
    top_k_podobnych,
)


def test_podobienstwo():
    assert np.isclose(podobienstwo_kosinusowe(np.array([1.0, 0]), np.array([0, 2.0])), 0)
    assert np.isclose(podobienstwo_kosinusowe(np.array([1.0, 2]), np.array([2, 4.0])), 1)
    assert np.isclose(podobienstwo_kosinusowe(np.array([1.0, 0]), np.array([-1.0, 0])), -1)


def test_macierz_podobienstw():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(6, 4))
    M = macierz_podobienstw(X)
    assert M.shape == (6, 6)
    assert np.allclose(np.diag(M), 1)
    assert np.allclose(M, M.T)
    assert np.isclose(M[1, 3], podobienstwo_kosinusowe(X[1], X[3]))


def test_top_k():
    X = np.array([[1.0, 0], [0.9, 0.1], [0, 1], [0.7, 0.3], [-1, 0]])
    assert top_k_podobnych(X, 0, 2) == [1, 3]
    assert 0 not in top_k_podobnych(X, 0, 4)


def test_normalizacja_i_standaryzacja():
    X = np.array([[3.0, 4], [1, 0]])
    assert np.allclose(normalizuj_wiersze(X), [[0.6, 0.8], [1, 0]])
    Z = standaryzuj_kolumny(np.array([[1.0, 10], [2, 20], [3, 30]]))
    assert np.allclose(Z.mean(axis=0), 0)
    assert np.allclose(Z.std(axis=0), 1)


def test_softmax():
    s = softmax(np.array([1.0, 2, 3]))
    assert np.isclose(s.sum(), 1)
    assert np.all(np.diff(s) > 0)
    duze = softmax(np.array([1000.0, 1001]))
    assert np.all(np.isfinite(duze))
    assert np.allclose(softmax(np.array([[1.0, 1], [0, 0]])), 0.5)
