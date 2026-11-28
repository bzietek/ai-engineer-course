# Git i GitHub w praktyce

Moduł 1: Python i Git (szybka powtórka) · około 90 min (2 dni nauki)

Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.

## Zadanie 1: Gałęzie i rebase (~30 min)

Przeczytaj Pro Git rozdziały 3.1–3.3 i 3.6 (rebase).

Materiały:
- [Pro Git: gałęzie (PL)](https://git-scm.com/book/pl/v2/Ga%C5%82%C4%99zie-Gita-Czym-jest-ga%C5%82%C4%85%C5%BA)
- [Rebase](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)

## Zadanie 2: Konflikt i squash (~40 min)

Utwórz gałęzie `a` i `b`, które zmieniają tę samą linię w `konflikt.txt`. Scal je i rozwiąż konflikt. Potem zrób 3 drobne commity i połącz je w jeden przez `git rebase -i`.

Materiały:
- [Konflikty](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line)

## Zadanie 3: Praca przez pull requesty (~20 min)

Od teraz każda lekcja to gałąź `lekcja/<id>` i PR do `main`. Włącz na GitHubie regułę, że do `main` wchodzi się tylko przez PR. Commity pisz w stylu Conventional Commits.

Materiały:
- [Conventional Commits](https://www.conventionalcommits.org/pl/v1.0.0/)
- [Branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

## Jak sprawdzić

- Jeśli w folderze jest `test_zadania.py`: `uv run pytest moduly/01-python-git/05-git`
- W Claude Code: `/sprawdz moduly/01-python-git/05-git` (przegląd kodu jak na code review)
- Utknąłeś? `/podpowiedz git` daje podpowiedź bez gotowego rozwiązania.
