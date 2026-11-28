# Projekt modułu: porządki i release

Moduł 3: Backend: FastAPI, testy, Docker, CI · około 70 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Struktura projektu (~50 min)

Podziel kod na `routers/`, `models.py`, `db.py`, `config.py`. README z diagramem architektury w mermaid i uruchomieniem jedną komendą.

Materiały:
- [Bigger applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [Mermaid na GitHubie](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)

## Zadanie 2: Release v0.1 (~20 min)

Tag `v0.1.0` i release na GitHubie z opisem zmian.

Materiały:
- [Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/03-backend/06-projekt-api`
- W Claude Code: `/sprawdz moduly/03-backend/06-projekt-api` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz m3p` daje podpowiedź bez gotowego rozwiązania.
