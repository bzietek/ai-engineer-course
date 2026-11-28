# PROJEKT 2: Agent SQL do analizy danych

Moduł 6: Ewaluacja i agenci (LangGraph, MCP) · około 275 min (4 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Bezpieczne narzędzia (~50 min)

Na bazie taxi z modułu 2: `lista_tabel`, `opis_tabeli`, `wykonaj_zapytanie` (tylko SELECT, użytkownik bazy tylko do odczytu, limit wierszy, timeout).

## Zadanie 2: Agent (~80 min)

LangGraph: pytanie, plan, SQL, poprawianie błędów SQL, odpowiedź z tabelą wyników.

## Zadanie 3: Evals agenta (~55 min)

25 pytań z oczekiwanym wynikiem zapytania. Metryka: odsetek poprawnych wyników.

## Zadanie 4: API i UI (~60 min)

FastAPI + Streamlit, kroki agenta widoczne w UI.

## Zadanie 5: README (~30 min)

Osobne publiczne repo `agent-sql`, README jak w projekcie 1.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/06-ewaluacja-agenci/05-projekt-agent`
- W Claude Code: `/sprawdz moduly/06-ewaluacja-agenci/05-projekt-agent` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz m6p` daje podpowiedź bez gotowego rozwiązania.
