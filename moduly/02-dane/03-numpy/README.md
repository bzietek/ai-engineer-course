# NumPy: wektory i podobieństwo

Moduł 2: Dane: SQL, NumPy, pandas · około 85 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Podobieństwo kosinusowe (~40 min)

W `zadania.py`: `podobienstwo_kosinusowe(a, b)`, `macierz_podobienstw(X)` zwracająca macierz n×n bez pętli oraz `top_k_podobnych(X, i, k)` zwracająca indeksy k najbardziej podobnych wierszy do wiersza i (bez niego samego). Użyjesz tego w RAG.

Materiały:
- [NumPy: absolute beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- [argsort](https://numpy.org/doc/stable/reference/generated/numpy.argsort.html)

## Zadanie 2: Normalizacja i softmax (~30 min)

`normalizuj_wiersze(X)` (norma L2 = 1), `standaryzuj_kolumny(X)` (średnia 0, odchylenie 1) i numerycznie stabilny `softmax(x)`.

Materiały:
- [Softmax i stabilność](https://cs231n.github.io/linear-classify/#softmax)

## Zadanie 3: Pomiar szybkości (~15 min)

Zmierz `timeit` pętlę w Pythonie vs `macierz_podobienstw` dla macierzy 2000×384. Wynik dopisz do `notatki.md`. Testy zielone, commit.

Materiały:
- [timeit](https://docs.python.org/3/library/timeit.html)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/02-dane/03-numpy`
- W Claude Code: `/sprawdz moduly/02-dane/03-numpy` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz np` daje podpowiedź bez gotowego rozwiązania.
