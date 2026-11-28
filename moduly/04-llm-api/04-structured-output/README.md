# Structured output i Pydantic

Moduł 4: LLM przez API i prompt engineering · około 90 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Ekstrakcja ofert pracy (~60 min)

Z 15 ogłoszeń (skopiuj z Just Join IT) wyciągnij `OfertaPracy(stanowisko, firma, widelki_min, widelki_max, lokalizacja, technologie, seniority)` przez structured output. Waliduj Pydantic i ponów zapytanie, gdy walidacja nie przejdzie.

Materiały:
- [Anthropic: structured outputs / tool use](https://docs.anthropic.com/)
- [OpenAI: structured outputs](https://platform.openai.com/docs/guides/structured-outputs)
- [instructor](https://python.useinstructor.com/)

## Zadanie 2: Analiza w SQL (~30 min)

Zapisz oferty do Postgresa i jednym zapytaniem wypisz 10 najczęstszych technologii.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/04-llm-api/04-structured-output`
- W Claude Code: `/sprawdz moduly/04-llm-api/04-structured-output` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz so` daje podpowiedź bez gotowego rozwiązania.
