# Terminal i zmienne środowiskowe

Moduł 1: Python i Git (szybka powtórka) · około 80 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Przypomnienie basha (~30 min)

Przejdź lekcje „The Shell” i „Data Wrangling” z Missing Semester (tylko ćwiczenia, których nie znasz).

Materiały:
- [Missing Semester: Shell](https://missing.csail.mit.edu/2020/course-shell/)
- [Data Wrangling](https://missing.csail.mit.edu/2020/data-wrangling/)

## Zadanie 2: Skrypt statystyk (~30 min)

W tym folderze napisz `statystyki.sh KATALOG`, który wypisze: liczbę plików .py, łączną liczbę linii w nich i 5 najdłuższych plików. Użyj find, wc, sort i head. Uruchom go na całym repo.

Materiały:
- [find](https://man7.org/linux/man-pages/man1/find.1.html)

## Zadanie 3: Konfiguracja przez .env (~20 min)

Utwórz `.env.example` z `ANTHROPIC_API_KEY=` i `OPENAI_API_KEY=`. Napisz `config.py` z funkcją `wymagana_zmienna(nazwa)`, która zwraca wartość z `os.environ` albo rzuca czytelny błąd. Sprawdź, że `.env` jest w `.gitignore`.

Materiały:
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/01-python-git/04-terminal`
- W Claude Code: `/sprawdz moduly/01-python-git/04-terminal` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz cli` daje podpowiedź bez gotowego rozwiązania.
