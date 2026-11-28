# Tokeny, kontekst i koszty

Moduł 4: LLM przez API i prompt engineering · około 85 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Jak działa wywołanie modelu (~30 min)

Przeczytaj o tokenach, oknie kontekstu, temperaturze i max_tokens w dokumentacji obu dostawców.

Materiały:
- [Anthropic: docs](https://docs.anthropic.com/)
- [OpenAI: text generation](https://platform.openai.com/docs/guides/text)

## Zadanie 2: Tokeny po polsku (~30 min)

Policz tokeny tych samych 3 tekstów po polsku i angielsku (tiktoken oraz endpoint count tokens). Zapisz, o ile drożej wychodzi polski.

Materiały:
- [tiktoken](https://github.com/openai/tiktoken)
- [Anthropic: token counting](https://docs.anthropic.com/)

## Zadanie 3: Kalkulator kosztów (~25 min)

`koszt.py`: `szacuj_koszt(tokeny_we, tokeny_wy, model)` z cenami z cenników. Policz miesięczny koszt 1000 zapytań dziennie dla 3 modeli.

Materiały:
- [Cennik Anthropic](https://www.anthropic.com/pricing)
- [Cennik OpenAI](https://openai.com/api/pricing/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/04-llm-api/01-tokeny-koszty`
- W Claude Code: `/sprawdz moduly/04-llm-api/01-tokeny-koszty` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz llm0` daje podpowiedź bez gotowego rozwiązania.
