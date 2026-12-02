# Kurs Junior AI Engineer

Ćwiczenia, testy i projekty do portfolio. Program opiera się na analizie ofert pracy z listopada 2026
([raport](https://claude.ai/artifact/KHm4h9JypMVDmS9P3vXpt2)).

Aplikacja z planem dnia, listą zadań, powtórkami i quizami: **[Ścieżka AI Engineera](https://claude.ai/artifact/F4kyT2v3Q7VQSbfKmz5PKg)**

## Jak wygląda dzień (100 minut)

1. **15 min: quiz.** Otwórz aplikację, zakładka Dziś, przycisk „Start quizu”. Quiz dotyczy lekcji, która czeka na powtórkę.
2. **70 min: zadania.** Aplikacja pokazuje następne zadanie, folder w tym repo i materiały. Rób zadania po kolei i odhaczaj je. Czego nie skończysz, przechodzi na następny dzień.
3. **15 min: zamknięcie dnia.** Notatka w aplikacji (co było nowe, czego nie rozumiem, pytanie na rozmowę), potem commit i push:
   ```bash
   git add -A && git commit -m "py1: opis tego, co zrobiłeś" && git push
   ```
   Ten blok jest stały: kiedy timer go pokaże, przerywasz zadanie, nawet w połowie.

Utknąłeś? W Claude Code w tym repo:

| Komenda | Co robi |
|---|---|
| `/zadanie py1 2` | rozpisuje zadanie na małe kroki |
| `/podpowiedz py1` | daje podpowiedź bez gotowego rozwiązania |
| `/sprawdz moduly/01-python-git/01-kolekcje-funkcje` | testy i code review Twojego kodu |
| `/pytania py1` | 5 pytań rekrutacyjnych z oceną odpowiedzi |

## Start

```bash
# raz: zainstaluj uv (https://docs.astral.sh/uv/getting-started/installation/)
uv sync
uv run pytest moduly/01-python-git/01-kolekcje-funkcje   # na start testy są czerwone
```

## Moduły

| # | Moduł | Umiejętności z ofert | Efekt |
|---|---|---|---|
| 1 | [Python i Git (szybka powtórka)](moduly/01-python-git/README.md) | #1 Python, #10 Git | CLI `notatki` z testami w repo z czystą historią |
| 2 | [Dane: SQL, NumPy, pandas](moduly/02-dane/README.md) | #9 SQL, #16 pandas i NumPy | Raport z danych taxi w PostgreSQL + pandas |
| 3 | [Backend: FastAPI, testy, Docker, CI](moduly/03-backend/README.md) | #8 FastAPI, #11 Docker, #19 testy i CI/CD, #27 demo UI | API bazy wiedzy w Dockerze z testami i CI (szkielet projektu RAG) |
| 4 | [LLM przez API i prompt engineering](moduly/04-llm-api/README.md) | #2 LLM przez API, #3 prompt engineering | Czat i podsumowania dokumentów w API asystenta |
| 5 | [RAG, embeddingi i bazy wektorowe](moduly/05-rag/README.md) | #4 RAG, #5 embeddingi i bazy wektorowe, #15 LangChain/LlamaIndex | PROJEKT 1: Asystent prawa pracy (RAG) |
| 6 | [Ewaluacja i agenci (LangGraph, MCP)](moduly/06-ewaluacja-agenci/README.md) | #6 evals, #7 agenci i tool calling, #15 LangGraph | Ewaluacja projektu 1 i PROJEKT 2: agent analizujący dane przez SQL |
| 7 | [Chmura, LLMOps i bezpieczeństwo](moduly/07-chmura-llmops/README.md) | #14 Azure lub AWS, #22 obserwowalność, #26 bezpieczeństwo LLM | Oba projekty wdrożone publicznie z monitoringiem |
| 8 | [ML i matematyka (powtórka pod rozmowy)](moduly/08-ml-powtorka/README.md) | #13 ML, #17 PyTorch, #18 Hugging Face, #20 matematyka, #24 transformery | Twój istniejący projekt ML dopracowany do portfolio |
| 9 | [Rozszerzenia](moduly/09-rozszerzenia/README.md) | #21 fine-tuning, #23 Databricks, #25 Kubernetes, #30 Ollama i vLLM | Fine-tuning małego modelu, podstawy Databricks i Kubernetes |
| R | [Rozmowy i portfolio](moduly/R-rozmowy/README.md) | algorytmy, system design, CV, rozmowa behawioralna | Pewność na rozmowie technicznej i HR |

Moduł R (rozmowy) idzie równolegle po module 2: aplikacja podsuwa go we wtorki i piątki.

Program zmienia się w `kurs/kurs.py`, potem `uv run python kurs/generuj.py`.
