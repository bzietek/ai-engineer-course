# Azure: kontenery i modele

Moduł 7: Chmura, LLMOps i bezpieczeństwo · około 220 min (4 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Konto i budżet (~30 min)

Konto Azure (darmowe lub studenckie). Najpierw ustaw budżet i alert kosztów.

Materiały:
- [Azure free account](https://azure.microsoft.com/free/)
- [Cost budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)

## Zadanie 2: Container Apps (~60 min)

Quickstart Azure Container Apps: wdróż obraz z Azure Container Registry.

Materiały:
- [Container Apps quickstart](https://learn.microsoft.com/azure/container-apps/quickstart-portal)

## Zadanie 3: Model w Azure (~50 min)

Wdróż model w Azure AI Foundry (Azure OpenAI) i dodaj trzecią implementację `LLMClient`.

Materiały:
- [Azure OpenAI quickstart](https://learn.microsoft.com/azure/ai-services/openai/quickstart)

## Zadanie 4: Wdrożenie projektu 1 (~80 min)

Asystent w Container Apps, Postgres Flexible Server z pgvector, sekrety w ustawieniach aplikacji. Publiczny link w README.

Materiały:
- [pgvector w Azure](https://learn.microsoft.com/azure/postgresql/flexible-server/how-to-use-pgvector)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/07-chmura-llmops/01-azure`
- W Claude Code: `/sprawdz moduly/07-chmura-llmops/01-azure` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz cloud` daje podpowiedź bez gotowego rozwiązania.
