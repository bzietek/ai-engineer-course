# Projekt modułu: LLM w API asystenta

Moduł 4: LLM przez API i prompt engineering · około 125 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Czat ze streamingiem (~50 min)

W `projekty/asystent` dodaj `POST /czat` ze streamingiem (`StreamingResponse`) i historią rozmowy.

Materiały:
- [StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse)

## Zadanie 2: Podsumowanie dokumentu (~35 min)

`POST /dokumenty/{id}/podsumowanie` zwraca `Podsumowanie(tldr, kluczowe_punkty, tagi)`.

## Zadanie 3: Czat w UI i testy (~40 min)

Czat w Streamlit (`st.chat_message`, streaming). Testy endpointów z podstawionym sztucznym `LLMClient`.

Materiały:
- [Streamlit: chat app](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/04-llm-api/05-projekt-czat`
- W Claude Code: `/sprawdz moduly/04-llm-api/05-projekt-czat` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz m4p` daje podpowiedź bez gotowego rozwiązania.
