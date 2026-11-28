# Docker i docker compose

Moduł 3: Backend: FastAPI, testy, Docker, CI · około 115 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Podstawy Dockera (~30 min)

Docker Get started: części o obrazach, kontenerach i compose.

Materiały:
- [Docker: Get started](https://docs.docker.com/get-started/)

## Zadanie 2: Dockerfile (~45 min)

Dockerfile dla API: `python:3.12-slim`, zależności przez uv, użytkownik bez roota, `uvicorn` na porcie 8000.

Materiały:
- [uv w Dockerze](https://docs.astral.sh/uv/guides/integration/docker/)
- [FastAPI w kontenerze](https://fastapi.tiangolo.com/deployment/docker/)

## Zadanie 3: docker compose (~40 min)

`docker-compose.yml`: api + postgres z healthcheck i wolumenem. Po `docker compose up` działa `http://localhost:8000/docs`.

Materiały:
- [Compose file](https://docs.docker.com/reference/compose-file/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/03-backend/03-docker`
- W Claude Code: `/sprawdz moduly/03-backend/03-docker` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz dock` daje podpowiedź bez gotowego rozwiązania.
