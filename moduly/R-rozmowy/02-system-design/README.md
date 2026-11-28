# System design aplikacji AI

Moduł R: Rozmowy i portfolio · około 180 min (3 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Podstawy (~60 min)

Rozdziały o wymaganiach i architekturze systemów ML oraz wzorce aplikacji LLM.

Materiały:
- [Chip Huyen: Building LLM applications](https://huyenchip.com/2023/04/11/llm-engineering.html)
- [Chip Huyen: AI Engineering (książka)](https://huyenchip.com/books/)

## Zadanie 2: Asystent RAG dla firmy (~60 min)

Zaprojektuj asystenta dla 10 tys. pracowników: wymagania, architektura (diagram), koszt miesięczny, opóźnienie, skalowanie, monitoring, bezpieczeństwo. Wyjaśnij to w 10 minut na głos.

## Zadanie 3: Wyszukiwarka ofert z AI (~60 min)

Drugi projekt systemu: dopasowanie CV do ofert pracy. Ta sama struktura odpowiedzi.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/R-rozmowy/02-system-design`
- W Claude Code: `/sprawdz moduly/R-rozmowy/02-system-design` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz sd` daje podpowiedź bez gotowego rozwiązania.
