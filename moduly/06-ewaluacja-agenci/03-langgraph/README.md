# Agent w LangGraph

Moduł 6: Ewaluacja i agenci (LangGraph, MCP) · około 135 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: LangGraph (~50 min)

Quickstart, a potem przepisz pętlę z poprzedniej lekcji na `StateGraph`.

Materiały:
- [LangGraph docs](https://langchain-ai.github.io/langgraph/)

## Zadanie 2: Kalkulator urlopu (~60 min)

Agent liczy wymiar urlopu według Kodeksu pracy, cytuje artykuł i dopytuje o brakujące dane (human-in-the-loop).

Materiały:
- [Human-in-the-loop](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/)

## Zadanie 3: Pamięć i limity (~25 min)

Checkpointer do pamięci rozmowy i limit kroków.

Materiały:
- [Persistence](https://langchain-ai.github.io/langgraph/concepts/persistence/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/06-ewaluacja-agenci/03-langgraph`
- W Claude Code: `/sprawdz moduly/06-ewaluacja-agenci/03-langgraph` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz agent` daje podpowiedź bez gotowego rozwiązania.
