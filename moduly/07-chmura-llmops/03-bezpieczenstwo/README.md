# Bezpieczeństwo aplikacji LLM

Moduł 7: Chmura, LLMOps i bezpieczeństwo · około 130 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: OWASP Top 10 for LLM (~30 min)

Przeczytaj listę i zanotuj, które punkty dotyczą Twoich projektów.

Materiały:
- [OWASP GenAI](https://genai.owasp.org/llm-top-10/)

## Zadanie 2: Atakuj własne projekty (~50 min)

15 ataków: prompt injection ukryty w dokumencie, wyciągnięcie system promptu, próba zapisu do bazy przez agenta SQL. Zapisz wyniki.

## Zadanie 3: Zabezpieczenia (~50 min)

Oddzielenie instrukcji od danych, walidacja wejścia, użytkownik bazy tylko do odczytu, maskowanie PESEL i e-maili w logach. Powtórz ataki.

Materiały:
- [Microsoft Presidio](https://microsoft.github.io/presidio/)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/07-chmura-llmops/03-bezpieczenstwo`
- W Claude Code: `/sprawdz moduly/07-chmura-llmops/03-bezpieczenstwo` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz safe` daje podpowiedź bez gotowego rozwiązania.
