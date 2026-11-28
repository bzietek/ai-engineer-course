# SDK, streaming i obsługa błędów

Moduł 4: LLM przez API i prompt engineering · około 140 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Czat w terminalu (~40 min)

`czat.py`: pętla rozmowy z historią wiadomości i system promptem wczytanym z pliku.

Materiały:
- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python)
- [OpenAI Python SDK](https://github.com/openai/openai-python)

## Zadanie 2: Streaming (~25 min)

Odpowiedź pojawia się w terminalu na bieżąco.

Materiały:
- [Anthropic: streaming](https://docs.anthropic.com/)
- [OpenAI: streaming](https://platform.openai.com/docs/guides/streaming-responses)

## Zadanie 3: Wspólny interfejs (~45 min)

`LLMClient` jako `Protocol` z metodą `complete(messages, **opcje)`. Dwie implementacje (Anthropic, OpenAI) wybierane zmienną `LLM_PROVIDER`.

Materiały:
- [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol)

## Zadanie 4: Błędy i limity (~30 min)

Ponawianie z backoff przy 429 i 5xx (tenacity), timeout, logowanie zużycia tokenów na każde wywołanie.

Materiały:
- [tenacity](https://tenacity.readthedocs.io/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/04-llm-api/02-sdk`
- W Claude Code: `/sprawdz moduly/04-llm-api/02-sdk` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz api` daje podpowiedź bez gotowego rozwiązania.
