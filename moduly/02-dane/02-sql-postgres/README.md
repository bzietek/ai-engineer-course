# PostgreSQL: funkcje okna, CTE, indeksy

Moduł 2: Dane: SQL, NumPy, pandas · około 115 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Postgres w Dockerze (~30 min)

Uruchom `docker run --name pg -e POSTGRES_PASSWORD=haslo -p 5432:5432 -d postgres:16` i załaduj `Chinook_PostgreSql.sql` przez `psql`.

Materiały:
- [Obraz postgres](https://hub.docker.com/_/postgres)
- [psql](https://www.postgresql.org/docs/current/app-psql.html)

## Zadanie 2: 5 zapytań analitycznych (~60 min)

W `okna.sql`: (1) ranking utworów w każdym gatunku wg sprzedanych sztuk (RANK), (2) skumulowany przychód miesięczny (SUM OVER), (3) zmiana przychodu miesiąc do miesiąca w % (LAG), (4) 3 najlepszych klientów w każdym kraju (CTE + ROW_NUMBER), (5) udział gatunku w przychodzie w %.

Materiały:
- [Window functions](https://www.postgresql.org/docs/current/tutorial-window.html)
- [WITH (CTE)](https://www.postgresql.org/docs/current/queries-with.html)

## Zadanie 3: Indeks i EXPLAIN (~25 min)

Uruchom `EXPLAIN ANALYZE` dla zapytania filtrującego `invoice_line` po `track_id`. Dodaj indeks i zapisz w `notatki.md` czas przed i po.

Materiały:
- [EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/02-dane/02-sql-postgres`
- W Claude Code: `/sprawdz moduly/02-dane/02-sql-postgres` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz sql2` daje podpowiedź bez gotowego rozwiązania.
