# Własny serwer MCP

Moduł 6: Ewaluacja i agenci (LangGraph, MCP) · około 85 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: MCP (~25 min)

Czym jest Model Context Protocol i jak działa serwer w Pythonie.

Materiały:
- [MCP: introduction](https://modelcontextprotocol.io/introduction)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Zadanie 2: Serwer `kodeks-mcp` (~60 min)

Narzędzia `szukaj_artykulu(zapytanie)` i `pobierz_artykul(numer)`. Podłącz do Claude Code (`claude mcp add`) i zadaj pytanie o urlop.

Materiały:
- [Claude Code: MCP](https://docs.anthropic.com/en/docs/claude-code/mcp)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/06-ewaluacja-agenci/04-mcp`
- W Claude Code: `/sprawdz moduly/06-ewaluacja-agenci/04-mcp` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz mcp` daje podpowiedź bez gotowego rozwiązania.
