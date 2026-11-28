# Prompt engineering z pomiarem

Moduł 4: LLM przez API i prompt engineering · około 140 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Techniki (~40 min)

Przeczytaj przewodnik prompt engineering: jasne instrukcje, przykłady (few-shot), tagi XML, rozumowanie krok po kroku.

Materiały:
- [Anthropic: prompt engineering](https://docs.anthropic.com/)
- [OpenAI: prompting](https://platform.openai.com/docs/guides/prompt-engineering)

## Zadanie 2: Zbiór testowy (~40 min)

Klasyfikator zgłoszeń klienta: kategorie reklamacja, zwrot, pytanie, spam. Przygotuj `zgloszenia.jsonl` z 40 przykładami i etykietami (możesz wygenerować modelem, ale sprawdź każdy).

## Zadanie 3: 4 wersje promptu (~60 min)

`ewaluuj.py` liczy accuracy. Wersje: v1 zero-shot, v2 z opisem kategorii, v3 few-shot, v4 z rozumowaniem. Tabela wyników i kosztów w `notatki.md`.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/04-llm-api/03-prompty`
- W Claude Code: `/sprawdz moduly/04-llm-api/03-prompty` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz pe` daje podpowiedź bez gotowego rozwiązania.
