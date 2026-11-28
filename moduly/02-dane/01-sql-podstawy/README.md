# SQL: zapytania na bazie Chinook

Moduł 2: Dane: SQL, NumPy, pandas · około 100 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Rozgrzewka (~25 min)

Jeśli SQL jest zardzewiały, przejdź lekcje 1–12 w SQLBolt. Jeśli nie, pomiń.

Materiały:
- [SQLBolt](https://sqlbolt.com/)

## Zadanie 2: 10 zapytań (~75 min)

Pobierz `Chinook_Sqlite.sqlite` i w `zapytania.sql` napisz: (1) 10 najdroższych utworów, (2) liczba utworów na gatunek malejąco, (3) przychód na kraj (Invoice.Total) malejąco, (4) artyści z więcej niż 10 albumami, (5) 5 klientów, którzy wydali najwięcej, z imieniem i nazwiskiem, (6) pracownik obsługi z największą sprzedażą (Customer.SupportRepId), (7) utwory nigdy niekupione, (8) średnia długość utworu na album w minutach, (9) przychód miesięczny w 2013, (10) gatunki, których udział w przychodzie przekracza 5%.

Materiały:
- [Chinook (pobierz plik)](https://github.com/lerocha/chinook-database/releases)
- [SQLite: SELECT](https://www.sqlite.org/lang_select.html)
- [DB Browser for SQLite](https://sqlitebrowser.org/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/02-dane/01-sql-podstawy`
- W Claude Code: `/sprawdz moduly/02-dane/01-sql-podstawy` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz sql1` daje podpowiedź bez gotowego rozwiązania.
