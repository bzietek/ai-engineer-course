# CI w GitHub Actions

Moduł 3: Backend: FastAPI, testy, Docker, CI · około 60 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Workflow CI (~45 min)

`.github/workflows/ci.yml`: przy push i PR uruchamia `uv sync`, ruff, mypy i pytest z usługą postgres.

Materiały:
- [GitHub Actions: Python](https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python)
- [Service containers](https://docs.github.com/en/actions/use-cases-and-examples/using-containerized-services/creating-postgresql-service-containers)
- [setup-uv](https://github.com/astral-sh/setup-uv)

## Zadanie 2: Wymagany zielony CI (~15 min)

Badge CI w README i reguła: merge do `main` tylko przy zielonym CI.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/03-backend/04-ci`
- W Claude Code: `/sprawdz moduly/03-backend/04-ci` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz ci` daje podpowiedź bez gotowego rozwiązania.
