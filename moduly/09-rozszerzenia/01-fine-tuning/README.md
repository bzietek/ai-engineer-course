# Fine-tuning z LoRA

Moduł 9: Rozszerzenia · około 150 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Kiedy fine-tuning, a kiedy RAG (~30 min)

Przeczytaj i zapisz 5 zasad wyboru.

Materiały:
- [Hugging Face: LLM course](https://huggingface.co/learn/llm-course)

## Zadanie 2: QLoRA w Colabie (~90 min)

Dotrenuj mały model (np. Qwen2.5-0.5B-Instruct) na klasyfikacji zgłoszeń z modułu 4. Rozszerz zbiór do 300 przykładów.

Materiały:
- [PEFT: LoRA](https://huggingface.co/docs/peft/main/en/developer_guides/lora)
- [TRL SFTTrainer](https://huggingface.co/docs/trl/sft_trainer)
- [Google Colab](https://colab.research.google.com/)

## Zadanie 3: Porównanie (~30 min)

Fine-tuning vs few-shot z modułu 4: accuracy, koszt, czas odpowiedzi. Tabela w README.

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/09-rozszerzenia/01-fine-tuning`
- W Claude Code: `/sprawdz moduly/09-rozszerzenia/01-fine-tuning` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz ft` daje podpowiedź bez gotowego rozwiązania.
