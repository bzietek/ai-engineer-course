# Testy i jakość kodu

Moduł 3: Backend: FastAPI, testy, Docker, CI · około 90 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Testy API (~60 min)

Testy `TestClient` dla każdego endpointu, w tym 404 i błąd walidacji 422. Fixture z osobną bazą testową i `dependency_overrides`.

Materiały:
- [FastAPI: Testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [Testing dependencies](https://fastapi.tiangolo.com/advanced/testing-dependencies/)
- [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)

## Zadanie 2: ruff, mypy, pre-commit (~30 min)

Skonfiguruj ruff (lint i format) oraz mypy w `pyproject.toml` i dodaj je do pre-commit.

Materiały:
- [Ruff](https://docs.astral.sh/ruff/)
- [pre-commit](https://pre-commit.com/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/03-backend/02-testy`
- W Claude Code: `/sprawdz moduly/03-backend/02-testy` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz test` daje podpowiedź bez gotowego rozwiązania.
