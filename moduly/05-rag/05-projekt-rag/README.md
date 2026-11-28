# PROJEKT 1: Asystent prawa pracy

Moduł 5: RAG, embeddingi i bazy wektorowe · około 155 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Endpoint pytań (~70 min)

`POST /pytanie` zwraca odpowiedź i źródła. Dodanie dokumentu automatycznie tnie go na fragmenty i liczy embeddingi.

## Zadanie 2: UI z cytatami (~45 min)

W Streamlit pod odpowiedzią rozwijane źródła z treścią artykułu.

## Zadanie 3: README do portfolio (~40 min)

Problem, architektura (mermaid), wyniki wyszukiwania z tabeli, 5 przykładowych pytań, jak uruchomić. Przenieś projekt do osobnego publicznego repo `asystent-prawa-pracy`.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/05-rag/05-projekt-rag`
- W Claude Code: `/sprawdz moduly/05-rag/05-projekt-rag` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz m5p` daje podpowiedź bez gotowego rozwiązania.
