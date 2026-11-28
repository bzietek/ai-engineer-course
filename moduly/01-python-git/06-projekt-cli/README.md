# Projekt modułu: CLI `notatki`

Moduł 1: Python i Git (szybka powtórka) · około 130 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Aplikacja CLI (~60 min)

W Typer napisz `notatki` z komendami: `dodaj "tekst" --tag praca`, `lista [--tag praca]`, `szukaj fraza`. Notatka to dataclass z datą utworzenia. Dane trzymaj w pliku JSON, którego ścieżkę ustawia zmienna `NOTATKI_PLIK`.

Materiały:
- [Typer: tutorial](https://typer.tiangolo.com/tutorial/)

## Zadanie 2: Testy CLI (~45 min)

Testy wszystkich 3 komend przez `typer.testing.CliRunner`, a plik danych w `tmp_path`.

Materiały:
- [Typer: testing](https://typer.tiangolo.com/tutorial/testing/)
- [pytest tmp_path](https://docs.pytest.org/en/stable/how-to/tmp_path.html)

## Zadanie 3: README i PR (~25 min)

README z instalacją (`uv run notatki ...`) i 3 przykładami użycia. PR, przegląd przez `/sprawdz` w Claude Code, merge.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/01-python-git/06-projekt-cli`
- W Claude Code: `/sprawdz moduly/01-python-git/06-projekt-cli` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz m1p` daje podpowiedź bez gotowego rozwiązania.
