# RAG: chunking, hybryda, reranking, cytaty

Moduł 5: RAG, embeddingi i bazy wektorowe · około 215 min (4 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Chunking (~50 min)

Porównaj 3 strategie: po artykule, stałe 500 tokenów z zakładką 50, podział rekurencyjny. Zmierz hit@5 dla każdej.

Materiały:
- [Pinecone: chunking strategies](https://www.pinecone.io/learn/chunking-strategies/)

## Zadanie 2: Wyszukiwanie hybrydowe (~55 min)

BM25 (`rank_bm25` lub full-text search w Postgresie) połączone z wektorami przez Reciprocal Rank Fusion. Zmierz.

Materiały:
- [rank_bm25](https://github.com/dorianbrown/rank_bm25)
- [RRF](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)

## Zadanie 3: Reranking (~40 min)

Cross-encoder `BAAI/bge-reranker-v2-m3` przestawia top-20 i zostawia top-5. Zmierz.

Materiały:
- [bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3)

## Zadanie 4: Generowanie z cytatami (~50 min)

Prompt z kontekstem: odpowiedź cytuje artykuły jako `[Art. 152]` i odmawia, gdy odpowiedzi nie ma w kontekście.

Materiały:
- [Anthropic: citations](https://docs.anthropic.com/)

## Zadanie 5: Tabela wyników (~20 min)

Tabela wszystkich wariantów (hit@5, MRR, czas) w `notatki.md` i wybór wersji do projektu.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/05-rag/03-rag`
- W Claude Code: `/sprawdz moduly/05-rag/03-rag` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz rag` daje podpowiedź bez gotowego rozwiązania.
