# Tool calling od zera

Moduł 6: Ewaluacja i agenci (LangGraph, MCP) · około 115 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Teoria (~25 min)

Jak model wywołuje narzędzia i jak wygląda pętla.

Materiały:
- [Anthropic: tool use](https://docs.anthropic.com/)
- [OpenAI: function calling](https://platform.openai.com/docs/guides/function-calling)

## Zadanie 2: Pętla bez frameworka (~60 min)

Narzędzia `kalkulator(wyrazenie)`, `szukaj_w_kodeksie(zapytanie)` (Twój retriever) i `dni_robocze(od, do)`. Model sam wybiera narzędzia, najwyżej 6 kroków.

## Zadanie 3: Błędy i logi (~30 min)

Błąd narzędzia wraca do modelu jako wynik. Każdy krok jest logowany (narzędzie, argumenty, czas).

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/06-ewaluacja-agenci/02-tool-calling`
- W Claude Code: `/sprawdz moduly/06-ewaluacja-agenci/02-tool-calling` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz tools` daje podpowiedź bez gotowego rozwiązania.
