# Ollama i vLLM

Moduł 9: Rozszerzenia · około 85 min (1 dzień nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Ollama (~40 min)

Uruchom model lokalnie i dodaj czwartą implementację `LLMClient`. Puść evals asystenta i porównaj.

Materiały:
- [Ollama](https://ollama.com/)
- [Ollama API](https://github.com/ollama/ollama/blob/main/docs/api.md)

## Zadanie 2: vLLM (~45 min)

vLLM w Colabie z API zgodnym z OpenAI. Zmierz przepustowość dla 50 równoległych zapytań (wzorzec z py3).

Materiały:
- [vLLM quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/09-rozszerzenia/02-modele-lokalne`
- W Claude Code: `/sprawdz moduly/09-rozszerzenia/02-modele-lokalne` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz local` daje podpowiedź bez gotowego rozwiązania.
