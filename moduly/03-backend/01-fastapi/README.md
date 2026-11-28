# FastAPI: API bazy wiedzy

Moduł 3: Backend: FastAPI, testy, Docker, CI · około 195 min (3 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Tutorial (~45 min)

Przejdź w tutorialu FastAPI: First Steps, Path Parameters, Query Parameters, Request Body i Response Model.

Materiały:
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)

## Zadanie 2: Endpointy dokumentów (~60 min)

W `projekty/asystent/app/main.py`: `POST /dokumenty` (tytul, tresc, tagi), `GET /dokumenty?tag=&limit=&offset=`, `GET /dokumenty/{id}` z 404 i `DELETE /dokumenty/{id}`. Modele Pydantic `DokumentIn` i `DokumentOut`. Na razie dane w słowniku w pamięci.

Materiały:
- [Handling errors](https://fastapi.tiangolo.com/tutorial/handling-errors/)
- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)

## Zadanie 3: Baza PostgreSQL (~60 min)

Przenieś dane do PostgreSQL przez SQLAlchemy 2.0. Konfigurację (URL bazy) czytaj przez `pydantic-settings` z `.env`.

Materiały:
- [FastAPI: SQL databases](https://fastapi.tiangolo.com/tutorial/sql-databases/)
- [SQLAlchemy 2.0 ORM quickstart](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)

## Zadanie 4: Upload pliku (~30 min)

`POST /dokumenty/upload` przyjmuje plik .txt lub .md i tworzy z niego dokument.

Materiały:
- [Request files](https://fastapi.tiangolo.com/tutorial/request-files/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/03-backend/01-fastapi`
- W Claude Code: `/sprawdz moduly/03-backend/01-fastapi` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz fa` daje podpowiedź bez gotowego rozwiązania.
