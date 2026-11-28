# Ewaluacja asystenta RAG

Moduł 6: Ewaluacja i agenci (LangGraph, MCP) · około 205 min (3 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Jak oceniać aplikacje LLM (~35 min)

Metryki RAG (faithfulness, answer relevancy, context precision) i pułapki LLM-as-judge.

Materiały:
- [Ragas: metrics](https://docs.ragas.io/en/stable/concepts/metrics/)
- [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/)

## Zadanie 2: Zbiór ewaluacyjny (~50 min)

`evals/dataset.jsonl`: 40 pytań z wzorcową odpowiedzią i artykułami, w tym 5 spoza zakresu, na które asystent powinien odmówić.

## Zadanie 3: Własny runner (~60 min)

`evals/run.py`: hit@5, wierność odpowiedzi (LLM-as-judge z rubryką 1–5), poprawna odmowa. Wyniki zapisuje do `evals/wyniki/<data>.json` i drukuje tabelę.

## Zadanie 4: Ragas lub DeepEval (~40 min)

Ta sama ewaluacja w gotowym narzędziu. Porównaj z własnym judge.

Materiały:
- [Ragas](https://docs.ragas.io/)
- [DeepEval](https://deepeval.com/docs/getting-started)

## Zadanie 5: Evals w CI (~20 min)

`make eval` i workflow uruchamiany ręcznie (workflow_dispatch). Wynik w README projektu 1.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/06-ewaluacja-agenci/01-ewaluacja`
- W Claude Code: `/sprawdz moduly/06-ewaluacja-agenci/01-ewaluacja` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz eval` daje podpowiedź bez gotowego rozwiązania.
