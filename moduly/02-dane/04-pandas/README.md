# pandas na danych NYC Taxi

Moduł 2: Dane: SQL, NumPy, pandas · około 165 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Pierwszy kontakt z danymi (~30 min)

Pobierz `yellow_tripdata_2024-01.parquet` i `taxi_zone_lookup.csv`. Wczytaj, obejrzyj `info()` i `describe()`. Zapisz w `notatki.md` 5 problemów z jakością danych.

Materiały:
- [NYC TLC Trip Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- [pandas: 10 minutes](https://pandas.pydata.org/docs/user_guide/10min.html)

## Zadanie 2: Czyszczenie danych (~50 min)

`wyczysc(df)` w `zadania.py` usuwa przejazdy z kwotą ≤ 0, dystansem 0 lub > 100 mil oraz czasem trwania ≤ 0 lub > 3 h. Dodaje kolumny `czas_min`, `godzina` i `dzien_tygodnia`. Test jest gotowy.

Materiały:
- [Indeksowanie i filtrowanie](https://pandas.pydata.org/docs/user_guide/indexing.html)
- [Daty: .dt](https://pandas.pydata.org/docs/user_guide/timeseries.html)

## Zadanie 3: Agregacje (~60 min)

W notebooku: średni napiwek w % wg godziny, 10 stref odbioru z największą liczbą kursów (merge ze strefami), przychód dzienny oraz `pivot_table` dzień tygodnia × godzina z liczbą kursów.

Materiały:
- [groupby](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [merge](https://pandas.pydata.org/docs/user_guide/merging.html)
- [pivot_table](https://pandas.pydata.org/docs/user_guide/reshaping.html)

## Zadanie 4: Zapis do Postgresa (~25 min)

Zapisz oczyszczone dane do PostgreSQL przez `to_sql` (SQLAlchemy) i sprawdź liczbę wierszy zapytaniem SQL.

Materiały:
- [to_sql](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/02-dane/04-pandas`
- W Claude Code: `/sprawdz moduly/02-dane/04-pandas` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz pd` daje podpowiedź bez gotowego rozwiązania.
