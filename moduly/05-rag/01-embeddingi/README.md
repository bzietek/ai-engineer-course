# Embeddingi i wyszukiwanie semantyczne

Moduł 5: RAG, embeddingi i bazy wektorowe · około 160 min (3 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Teoria (~25 min)

Czym są embeddingi i jak mierzy się podobieństwo.

Materiały:
- [Sentence Transformers](https://sbert.net/)
- [OpenAI: embeddings](https://platform.openai.com/docs/guides/embeddings)

## Zadanie 2: Korpus: Kodeks pracy (~50 min)

Pobierz tekst jednolity Kodeksu pracy (PDF z ISAP), wyciągnij tekst (pypdf) i podziel na artykuły wyrażeniem regularnym `Art. \d+`. Zapisz `artykuly.jsonl` (numer, dział, treść).

Materiały:
- [ISAP: Kodeks pracy](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19740240141)
- [pypdf](https://pypdf.readthedocs.io/)

## Zadanie 3: Wyszukiwarka (~45 min)

Embeddingi artykułów modelem `paraphrase-multilingual-MiniLM-L12-v2` i wyszukiwanie top-5 przez `top_k_podobnych` z modułu 2.

Materiały:
- [Model na Hugging Face](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)

## Zadanie 4: Pomiar trafności (~40 min)

`pytania.jsonl`: 25 pytań z numerem właściwego artykułu. Policz hit@5 i MRR. To Twój punkt odniesienia na cały moduł.

Materiały:
- [MRR](https://en.wikipedia.org/wiki/Mean_reciprocal_rank)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/05-rag/01-embeddingi`
- W Claude Code: `/sprawdz moduly/05-rag/01-embeddingi` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz emb` daje podpowiedź bez gotowego rozwiązania.
