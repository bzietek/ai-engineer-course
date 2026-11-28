# pgvector i Qdrant

Moduł 5: RAG, embeddingi i bazy wektorowe · około 125 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: pgvector (~60 min)

Obraz `pgvector/pgvector:pg16` w docker compose asystenta. Tabela `fragmenty(id, dokument_id, tresc, embedding vector(384), metadane jsonb)` z indeksem HNSW.

Materiały:
- [pgvector](https://github.com/pgvector/pgvector)
- [pgvector-python](https://github.com/pgvector/pgvector-python)

## Zadanie 2: Filtry po metadanych (~30 min)

Wyszukiwanie z filtrem po dziale kodeksu. Porównaj hit@5 z wersją NumPy.

## Zadanie 3: Qdrant dla porównania (~35 min)

Ta sama kolekcja w Qdrant (Docker). W `notatki.md` 5 zdań: kiedy pgvector, a kiedy osobna baza wektorowa.

Materiały:
- [Qdrant quickstart](https://qdrant.tech/documentation/quickstart/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/05-rag/02-bazy-wektorowe`
- W Claude Code: `/sprawdz moduly/05-rag/02-bazy-wektorowe` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz vdb` daje podpowiedź bez gotowego rozwiązania.
