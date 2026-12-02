# PyTorch i transformery

Moduł 8: ML i matematyka (powtórka pod rozmowy) · około 145 min (3 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Attention od środka (~60 min)

Obejrzyj „Let's build GPT” Karpathy'ego (do części o self-attention) albo przeczytaj The Illustrated Transformer.

Materiały:
- [Karpathy: Zero to Hero](https://karpathy.ai/zero-to-hero.html)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)

## Zadanie 2: Self-attention w PyTorch (~50 min)

Napisz jedną głowicę self-attention i porównaj wynik z `nn.MultiheadAttention` na losowych danych.

Materiały:
- [nn.MultiheadAttention](https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html)

## Zadanie 3: Hugging Face lokalnie (~35 min)

Tokenizer i model embeddingów z Hub lokalnie. Porównaj tokenizację polskiego tekstu w 2 modelach.

Materiały:
- [Transformers: quick tour](https://huggingface.co/docs/transformers/quicktour)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/08-ml-powtorka/03-transformery`
- W Claude Code: `/sprawdz moduly/08-ml-powtorka/03-transformery` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz dl` daje podpowiedź bez gotowego rozwiązania.
