"""Źródło prawdy programu kursu.

Uruchom `uv run python kurs/generuj.py`, aby z tego pliku wygenerować
`kurs/kurs.json` (czyta go aplikacja) i pliki README.md w folderach lekcji.

Zadanie: (tytuł, minuty, opis, [(nazwa materiału, url), ...])
"""

# Materiały używane w wielu miejscach
PYDOC = "https://docs.python.org/3/"
FASTAPI = "https://fastapi.tiangolo.com/tutorial/"
PYD = "https://docs.pydantic.dev/latest/"
ANTH = "https://docs.anthropic.com/"
OAI = "https://platform.openai.com/docs/"

MODULY = [
{
 "id": "m1", "kod": "1", "katalog": "01-python-git", "nazwa": "Python i Git (szybka powtórka)",
 "umiejetnosci": "#1 Python, #10 Git", "tag": "must-have",
 "opis": "Znasz to, więc idziesz szybko. Testy mówią, czy zadanie jest zrobione.",
 "efekt": "CLI `notatki` z testami w repo z czystą historią",
 "lekcje": [
  {"id": "py1", "katalog": "01-kolekcje-funkcje", "tytul": "Kolekcje i funkcje", "zadania": [
   ("Funkcje na słownikach", 40,
    "W `zadania.py` uzupełnij: `policz_slowa(tekst)` zwraca słownik słowo → liczba wystąpień (małe litery, bez interpunkcji); "
    "`top_n(liczniki, n)` zwraca n par (słowo, liczba) malejąco, a przy remisie alfabetycznie; "
    "`splaszcz(listy)` spłaszcza listę list o jeden poziom.",
    [("Dictionaries", PYDOC + "tutorial/datastructures.html#dictionaries"), ("collections.Counter", PYDOC + "library/collections.html#collections.Counter"), ("sorted i key", PYDOC + "howto/sorting.html")]),
   ("Grupowanie", 15,
    "`grupuj_po(rekordy, klucz)` grupuje listę słowników po wartości klucza i pomija rekordy bez tego klucza.",
    [("dict.setdefault", PYDOC + "library/stdtypes.html#dict.setdefault"), ("defaultdict", PYDOC + "library/collections.html#collections.defaultdict")]),
   ("Odwracanie i unikalne", 25,
    "`odwroc_slownik(d)` zamienia klucze z wartościami, a przy powtórzonych wartościach zbiera klucze w listę; "
    "`unikalne_w_kolejnosci(seq)` usuwa duplikaty, zachowując kolejność. Podpowiedź do drugiej: słowniki pamiętają kolejność wstawiania.",
    [("List comprehensions", PYDOC + "tutorial/datastructures.html#list-comprehensions"), ("dict.fromkeys", PYDOC + "library/stdtypes.html#dict.fromkeys")]),
   ("Wszystkie testy zielone", 10,
    "W katalogu głównym repo uruchom `uv run pytest moduly/01-python-git/01-kolekcje-funkcje`. Wszystkie testy muszą przejść.",
    [("uv: pierwsze kroki", "https://docs.astral.sh/uv/getting-started/")]),
  ]},
  {"id": "py2", "katalog": "02-klasy-wyjatki", "tytul": "Klasy, dataclasses i wyjątki", "zadania": [
   ("Koszyk zakupowy", 45,
    "W `zadania.py`: `@dataclass Produkt(nazwa, cena: Decimal, ilosc=1)`, wyjątek `BrakProduktuError` i klasa `Koszyk` z metodami "
    "`dodaj(produkt)` (ten sam produkt zwiększa ilość), `usun(nazwa)` (rzuca `BrakProduktuError`), `suma()` oraz `__len__` zwracającym liczbę sztuk.",
    [("dataclasses", PYDOC + "library/dataclasses.html"), ("Własne wyjątki", PYDOC + "tutorial/errors.html#user-defined-exceptions"), ("Decimal", PYDOC + "library/decimal.html")]),
   ("Rabaty z klasą abstrakcyjną", 35,
    "Klasa abstrakcyjna `Rabat` z metodą `zastosuj(kwota)`, implementacje `RabatProcentowy(procent)` i `RabatKwotowy(kwota)` (wynik nie spada poniżej 0). "
    "`Koszyk.suma(rabat=None)` uwzględnia rabat.",
    [("abc", PYDOC + "library/abc.html")]),
   ("Testy, ruff i commit", 15,
    "`uv run pytest moduly/01-python-git/02-klasy-wyjatki` i `uv run ruff check .` bez błędów. Commit.", []),
  ]},
  {"id": "py3", "katalog": "03-zaawansowany-python", "tytul": "Generatory, dekoratory, typing i async", "zadania": [
   ("Generatory", 30,
    "`czytaj_partiami(iterowalne, rozmiar)` zwraca kolejne listy po `rozmiar` elementów (ostatnia może być krótsza) i działa leniwie, także na nieskończonym generatorze.",
    [("Generatory", PYDOC + "howto/functional.html#generators"), ("itertools.islice", PYDOC + "library/itertools.html#itertools.islice")]),
   ("Dekoratory", 35,
    "`@mierz_czas` zapisuje czas ostatniego wywołania w `funkcja.ostatni_czas` i zachowuje `__name__`. "
    "`@ponawiaj(proby=3, wyjatki=(ValueError,))` ponawia wywołanie przy podanych wyjątkach, a po ostatniej próbie przepuszcza wyjątek dalej.",
    [("functools.wraps", PYDOC + "library/functools.html#functools.wraps"), ("Real Python: Primer on Decorators", "https://realpython.com/primer-on-python-decorators/")]),
   ("Context manager", 15,
    "`stoper()` jako context manager (`contextlib.contextmanager`) zwraca obiekt, który po wyjściu z bloku `with` ma atrybut `sekundy`.",
    [("contextlib", PYDOC + "library/contextlib.html#contextlib.contextmanager")]),
   ("Async z limitem współbieżności", 40,
    "`async def wykonaj_rownolegle(zadania, limit)` dostaje listę bezargumentowych funkcji async, uruchamia naraz najwyżej `limit` z nich (asyncio.Semaphore) i zwraca wyniki w kolejności wejścia. "
    "Ten wzorzec przyda się przy równoległych zapytaniach do LLM.",
    [("asyncio: Tasks", PYDOC + "library/asyncio-task.html"), ("Semaphore", PYDOC + "library/asyncio-sync.html#asyncio.Semaphore")]),
   ("Typy i testy", 15,
    "Dopisz pełne type hints. `uv run mypy moduly/01-python-git/03-zaawansowany-python/zadania.py` i pytest bez błędów. Commit.",
    [("typing", PYDOC + "library/typing.html"), ("mypy cheat sheet", "https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html")]),
  ]},
  {"id": "cli", "katalog": "04-terminal", "tytul": "Terminal i zmienne środowiskowe", "zadania": [
   ("Przypomnienie basha", 30, "Przejdź lekcje „The Shell” i „Data Wrangling” z Missing Semester (tylko ćwiczenia, których nie znasz).",
    [("Missing Semester: Shell", "https://missing.csail.mit.edu/2020/course-shell/"), ("Data Wrangling", "https://missing.csail.mit.edu/2020/data-wrangling/")]),
   ("Skrypt statystyk", 30,
    "W tym folderze napisz `statystyki.sh KATALOG`, który wypisze: liczbę plików .py, łączną liczbę linii w nich i 5 najdłuższych plików. Użyj find, wc, sort i head. Uruchom go na całym repo.",
    [("find", "https://man7.org/linux/man-pages/man1/find.1.html")]),
   ("Konfiguracja przez .env", 20,
    "Utwórz `.env.example` z `ANTHROPIC_API_KEY=` i `OPENAI_API_KEY=`. Napisz `config.py` z funkcją `wymagana_zmienna(nazwa)`, która zwraca wartość z `os.environ` albo rzuca czytelny błąd. Sprawdź, że `.env` jest w `.gitignore`.",
    [("python-dotenv", "https://pypi.org/project/python-dotenv/")]),
  ]},
  {"id": "git", "katalog": "05-git", "tytul": "Git i GitHub w praktyce", "zadania": [
   ("Gałęzie i rebase", 30, "Przeczytaj Pro Git rozdziały 3.1–3.3 i 3.6 (rebase).",
    [("Pro Git: gałęzie (PL)", "https://git-scm.com/book/pl/v2/Ga%C5%82%C4%99zie-Gita-Czym-jest-ga%C5%82%C4%85%C5%BA"), ("Rebase", "https://git-scm.com/book/en/v2/Git-Branching-Rebasing")]),
   ("Konflikt i squash", 40,
    "Utwórz gałęzie `a` i `b`, które zmieniają tę samą linię w `konflikt.txt`. Scal je i rozwiąż konflikt. Potem zrób 3 drobne commity i połącz je w jeden przez `git rebase -i`.",
    [("Konflikty", "https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line")]),
   ("Praca przez pull requesty", 20,
    "Od teraz każda lekcja to gałąź `lekcja/<id>` i PR do `main`. Włącz na GitHubie regułę, że do `main` wchodzi się tylko przez PR. Commity pisz w stylu Conventional Commits.",
    [("Conventional Commits", "https://www.conventionalcommits.org/pl/v1.0.0/"), ("Branch protection", "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches")]),
  ]},
  {"id": "m1p", "katalog": "06-projekt-cli", "tytul": "Projekt modułu: CLI `notatki`", "projekt": True, "zadania": [
   ("Aplikacja CLI", 60,
    "W Typer napisz `notatki` z komendami: `dodaj \"tekst\" --tag praca`, `lista [--tag praca]`, `szukaj fraza`. Notatka to dataclass z datą utworzenia. Dane trzymaj w pliku JSON, którego ścieżkę ustawia zmienna `NOTATKI_PLIK`.",
    [("Typer: tutorial", "https://typer.tiangolo.com/tutorial/")]),
   ("Testy CLI", 45, "Testy wszystkich 3 komend przez `typer.testing.CliRunner`, a plik danych w `tmp_path`.",
    [("Typer: testing", "https://typer.tiangolo.com/tutorial/testing/"), ("pytest tmp_path", "https://docs.pytest.org/en/stable/how-to/tmp_path.html")]),
   ("README i PR", 25, "README z instalacją (`uv run notatki ...`) i 3 przykładami użycia. PR, przegląd przez `/sprawdz` w Claude Code, merge.", []),
  ]},
 ]
},
{
 "id": "m2", "kod": "2", "katalog": "02-dane", "nazwa": "Dane: SQL, NumPy, pandas",
 "umiejetnosci": "#9 SQL, #16 pandas i NumPy", "tag": "must-have",
 "opis": "Na prawdziwych danych: baza Chinook (sklep muzyczny) i przejazdy taksówek NYC.",
 "efekt": "Raport z danych taxi w PostgreSQL + pandas",
 "lekcje": [
  {"id": "sql1", "katalog": "01-sql-podstawy", "tytul": "SQL: zapytania na bazie Chinook", "zadania": [
   ("Rozgrzewka", 25, "Jeśli SQL jest zardzewiały, przejdź lekcje 1–12 w SQLBolt. Jeśli nie, pomiń.", [("SQLBolt", "https://sqlbolt.com/")]),
   ("10 zapytań", 75,
    "Pobierz `Chinook_Sqlite.sqlite` i w `zapytania.sql` napisz: (1) 10 najdroższych utworów, (2) liczba utworów na gatunek malejąco, "
    "(3) przychód na kraj (Invoice.Total) malejąco, (4) artyści z więcej niż 10 albumami, (5) 5 klientów, którzy wydali najwięcej, z imieniem i nazwiskiem, "
    "(6) pracownik obsługi z największą sprzedażą (Customer.SupportRepId), (7) utwory nigdy niekupione, (8) średnia długość utworu na album w minutach, "
    "(9) przychód miesięczny w 2013, (10) gatunki, których udział w przychodzie przekracza 5%.",
    [("Chinook (pobierz plik)", "https://github.com/lerocha/chinook-database/releases"), ("SQLite: SELECT", "https://www.sqlite.org/lang_select.html"), ("DB Browser for SQLite", "https://sqlitebrowser.org/")]),
  ]},
  {"id": "sql2", "katalog": "02-sql-postgres", "tytul": "PostgreSQL: funkcje okna, CTE, indeksy", "zadania": [
   ("Postgres w Dockerze", 30,
    "Uruchom `docker run --name pg -e POSTGRES_PASSWORD=haslo -p 5432:5432 -d postgres:16` i załaduj `Chinook_PostgreSql.sql` przez `psql`.",
    [("Obraz postgres", "https://hub.docker.com/_/postgres"), ("psql", "https://www.postgresql.org/docs/current/app-psql.html")]),
   ("5 zapytań analitycznych", 60,
    "W `okna.sql`: (1) ranking utworów w każdym gatunku wg sprzedanych sztuk (RANK), (2) skumulowany przychód miesięczny (SUM OVER), "
    "(3) zmiana przychodu miesiąc do miesiąca w % (LAG), (4) 3 najlepszych klientów w każdym kraju (CTE + ROW_NUMBER), (5) udział gatunku w przychodzie w %.",
    [("Window functions", "https://www.postgresql.org/docs/current/tutorial-window.html"), ("WITH (CTE)", "https://www.postgresql.org/docs/current/queries-with.html")]),
   ("Indeks i EXPLAIN", 25,
    "Uruchom `EXPLAIN ANALYZE` dla zapytania filtrującego `invoice_line` po `track_id`. Dodaj indeks i zapisz w `notatki.md` czas przed i po.",
    [("EXPLAIN", "https://www.postgresql.org/docs/current/using-explain.html")]),
  ]},
  {"id": "np", "katalog": "03-numpy", "tytul": "NumPy: wektory i podobieństwo", "zadania": [
   ("Podobieństwo kosinusowe", 40,
    "W `zadania.py`: `podobienstwo_kosinusowe(a, b)`, `macierz_podobienstw(X)` zwracająca macierz n×n bez pętli oraz `top_k_podobnych(X, i, k)` zwracająca indeksy k najbardziej podobnych wierszy do wiersza i (bez niego samego). Użyjesz tego w RAG.",
    [("NumPy: absolute beginners", "https://numpy.org/doc/stable/user/absolute_beginners.html"), ("Broadcasting", "https://numpy.org/doc/stable/user/basics.broadcasting.html"), ("argsort", "https://numpy.org/doc/stable/reference/generated/numpy.argsort.html")]),
   ("Normalizacja i softmax", 30,
    "`normalizuj_wiersze(X)` (norma L2 = 1), `standaryzuj_kolumny(X)` (średnia 0, odchylenie 1) i numerycznie stabilny `softmax(x)`.",
    [("Softmax i stabilność", "https://cs231n.github.io/linear-classify/#softmax")]),
   ("Pomiar szybkości", 15,
    "Zmierz `timeit` pętlę w Pythonie vs `macierz_podobienstw` dla macierzy 2000×384. Wynik dopisz do `notatki.md`. Testy zielone, commit.", [("timeit", PYDOC + "library/timeit.html")]),
  ]},
  {"id": "pd", "katalog": "04-pandas", "tytul": "pandas na danych NYC Taxi", "zadania": [
   ("Pierwszy kontakt z danymi", 30,
    "Pobierz `yellow_tripdata_2024-01.parquet` i `taxi_zone_lookup.csv`. Wczytaj, obejrzyj `info()` i `describe()`. Zapisz w `notatki.md` 5 problemów z jakością danych.",
    [("NYC TLC Trip Data", "https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page"), ("pandas: 10 minutes", "https://pandas.pydata.org/docs/user_guide/10min.html")]),
   ("Czyszczenie danych", 50,
    "`wyczysc(df)` w `zadania.py` usuwa przejazdy z kwotą ≤ 0, dystansem 0 lub > 100 mil oraz czasem trwania ≤ 0 lub > 3 h. Dodaje kolumny `czas_min`, `godzina` i `dzien_tygodnia`. Test jest gotowy.",
    [("Indeksowanie i filtrowanie", "https://pandas.pydata.org/docs/user_guide/indexing.html"), ("Daty: .dt", "https://pandas.pydata.org/docs/user_guide/timeseries.html")]),
   ("Agregacje", 60,
    "W notebooku: średni napiwek w % wg godziny, 10 stref odbioru z największą liczbą kursów (merge ze strefami), przychód dzienny oraz `pivot_table` dzień tygodnia × godzina z liczbą kursów.",
    [("groupby", "https://pandas.pydata.org/docs/user_guide/groupby.html"), ("merge", "https://pandas.pydata.org/docs/user_guide/merging.html"), ("pivot_table", "https://pandas.pydata.org/docs/user_guide/reshaping.html")]),
   ("Zapis do Postgresa", 25, "Zapisz oczyszczone dane do PostgreSQL przez `to_sql` (SQLAlchemy) i sprawdź liczbę wierszy zapytaniem SQL.",
    [("to_sql", "https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html")]),
  ]},
  {"id": "viz", "katalog": "05-wykresy", "tytul": "Wykresy", "zadania": [
   ("4 wykresy z danych taxi", 50,
    "Histogram czasu kursu, liczba kursów wg godziny (linia), heatmapa dzień × godzina (seaborn) i boxplot napiwku wg typu płatności. Każdy z tytułem i opisanymi osiami, zapisany jako PNG.",
    [("seaborn tutorial", "https://seaborn.pydata.org/tutorial.html"), ("matplotlib quick start", "https://matplotlib.org/stable/users/explain/quick_start.html")]),
  ]},
  {"id": "m2p", "katalog": "06-projekt-raport", "tytul": "Projekt modułu: raport z danych taxi", "projekt": True, "zadania": [
   ("5 pytań biznesowych", 80,
    "Notebook `raport.ipynb` odpowiada na 5 pytań, np.: w których godzinach kierowca zarabia najwięcej na minutę? Które strefy dają najwyższe napiwki? Jak pogoda (weekend) zmienia ruch? Dane z Postgresa (SQL) plus pandas.", []),
   ("README z wnioskami", 30, "README: pytania, odpowiedzi w 1–2 zdaniach, najważniejsze wykresy. PR i merge.", []),
  ]},
 ]
},
{
 "id": "m3", "kod": "3", "katalog": "03-backend", "nazwa": "Backend: FastAPI, testy, Docker, CI",
 "umiejetnosci": "#8 FastAPI, #11 Docker, #19 testy i CI/CD, #27 demo UI", "tag": "must-have",
 "opis": "Budujesz API bazy wiedzy. W module 5 zamienisz je w asystenta RAG, czyli Twój główny projekt do portfolio.",
 "efekt": "API bazy wiedzy w Dockerze z testami i CI (szkielet projektu RAG)",
 "lekcje": [
  {"id": "fa", "katalog": "01-fastapi", "tytul": "FastAPI: API bazy wiedzy", "zadania": [
   ("Tutorial", 45, "Przejdź w tutorialu FastAPI: First Steps, Path Parameters, Query Parameters, Request Body i Response Model.", [("FastAPI tutorial", FASTAPI)]),
   ("Endpointy dokumentów", 60,
    "W `projekty/asystent/app/main.py`: `POST /dokumenty` (tytul, tresc, tagi), `GET /dokumenty?tag=&limit=&offset=`, `GET /dokumenty/{id}` z 404 i `DELETE /dokumenty/{id}`. Modele Pydantic `DokumentIn` i `DokumentOut`. Na razie dane w słowniku w pamięci.",
    [("Handling errors", FASTAPI + "handling-errors/"), ("Pydantic models", PYD + "concepts/models/")]),
   ("Baza PostgreSQL", 60,
    "Przenieś dane do PostgreSQL przez SQLAlchemy 2.0. Konfigurację (URL bazy) czytaj przez `pydantic-settings` z `.env`.",
    [("FastAPI: SQL databases", FASTAPI + "sql-databases/"), ("SQLAlchemy 2.0 ORM quickstart", "https://docs.sqlalchemy.org/en/20/orm/quickstart.html"), ("pydantic-settings", PYD + "concepts/pydantic_settings/")]),
   ("Upload pliku", 30, "`POST /dokumenty/upload` przyjmuje plik .txt lub .md i tworzy z niego dokument.", [("Request files", FASTAPI + "request-files/")]),
  ]},
  {"id": "test", "katalog": "02-testy", "tytul": "Testy i jakość kodu", "zadania": [
   ("Testy API", 60,
    "Testy `TestClient` dla każdego endpointu, w tym 404 i błąd walidacji 422. Fixture z osobną bazą testową i `dependency_overrides`.",
    [("FastAPI: Testing", FASTAPI + "testing/"), ("Testing dependencies", "https://fastapi.tiangolo.com/advanced/testing-dependencies/"), ("pytest fixtures", "https://docs.pytest.org/en/stable/how-to/fixtures.html")]),
   ("ruff, mypy, pre-commit", 30, "Skonfiguruj ruff (lint i format) oraz mypy w `pyproject.toml` i dodaj je do pre-commit.",
    [("Ruff", "https://docs.astral.sh/ruff/"), ("pre-commit", "https://pre-commit.com/")]),
  ]},
  {"id": "dock", "katalog": "03-docker", "tytul": "Docker i docker compose", "zadania": [
   ("Podstawy Dockera", 30, "Docker Get started: części o obrazach, kontenerach i compose.", [("Docker: Get started", "https://docs.docker.com/get-started/")]),
   ("Dockerfile", 45, "Dockerfile dla API: `python:3.12-slim`, zależności przez uv, użytkownik bez roota, `uvicorn` na porcie 8000.",
    [("uv w Dockerze", "https://docs.astral.sh/uv/guides/integration/docker/"), ("FastAPI w kontenerze", "https://fastapi.tiangolo.com/deployment/docker/")]),
   ("docker compose", 40, "`docker-compose.yml`: api + postgres z healthcheck i wolumenem. Po `docker compose up` działa `http://localhost:8000/docs`.",
    [("Compose file", "https://docs.docker.com/reference/compose-file/")]),
  ]},
  {"id": "ci", "katalog": "04-ci", "tytul": "CI w GitHub Actions", "zadania": [
   ("Workflow CI", 45, "`.github/workflows/ci.yml`: przy push i PR uruchamia `uv sync`, ruff, mypy i pytest z usługą postgres.",
    [("GitHub Actions: Python", "https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python"), ("Service containers", "https://docs.github.com/en/actions/use-cases-and-examples/using-containerized-services/creating-postgresql-service-containers"), ("setup-uv", "https://github.com/astral-sh/setup-uv")]),
   ("Wymagany zielony CI", 15, "Badge CI w README i reguła: merge do `main` tylko przy zielonym CI.", []),
  ]},
  {"id": "ui", "katalog": "05-demo-ui", "tytul": "Demo UI w Streamlit", "zadania": [
   ("Interfejs bazy wiedzy", 60, "`projekty/asystent/ui/app.py`: lista dokumentów, formularz dodawania i upload pliku. UI woła Twoje API przez httpx.",
    [("Streamlit: get started", "https://docs.streamlit.io/get-started"), ("httpx", "https://www.python-httpx.org/quickstart/")]),
  ]},
  {"id": "m3p", "katalog": "06-projekt-api", "tytul": "Projekt modułu: porządki i release", "projekt": True, "zadania": [
   ("Struktura projektu", 50, "Podziel kod na `routers/`, `models.py`, `db.py`, `config.py`. README z diagramem architektury w mermaid i uruchomieniem jedną komendą.",
    [("Bigger applications", FASTAPI + "bigger-applications/"), ("Mermaid na GitHubie", "https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams")]),
   ("Release v0.1", 20, "Tag `v0.1.0` i release na GitHubie z opisem zmian.", [("Releases", "https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository")]),
  ]},
 ]
},
{
 "id": "m4", "kod": "4", "katalog": "04-llm-api", "nazwa": "LLM przez API i prompt engineering",
 "umiejetnosci": "#2 LLM przez API, #3 prompt engineering", "tag": "must-have",
 "opis": "Najczęstsze wymaganie w ofertach AI Engineer obok Pythona. Uczysz się dwóch dostawców naraz.",
 "efekt": "Czat i podsumowania dokumentów w API asystenta",
 "lekcje": [
  {"id": "llm0", "katalog": "01-tokeny-koszty", "tytul": "Tokeny, kontekst i koszty", "zadania": [
   ("Jak działa wywołanie modelu", 30, "Przeczytaj o tokenach, oknie kontekstu, temperaturze i max_tokens w dokumentacji obu dostawców.",
    [("Anthropic: docs", ANTH), ("OpenAI: text generation", OAI + "guides/text")]),
   ("Tokeny po polsku", 30, "Policz tokeny tych samych 3 tekstów po polsku i angielsku (tiktoken oraz endpoint count tokens). Zapisz, o ile drożej wychodzi polski.",
    [("tiktoken", "https://github.com/openai/tiktoken"), ("Anthropic: token counting", ANTH)]),
   ("Kalkulator kosztów", 25, "`koszt.py`: `szacuj_koszt(tokeny_we, tokeny_wy, model)` z cenami z cenników. Policz miesięczny koszt 1000 zapytań dziennie dla 3 modeli.",
    [("Cennik Anthropic", "https://www.anthropic.com/pricing"), ("Cennik OpenAI", "https://openai.com/api/pricing/")]),
  ]},
  {"id": "api", "katalog": "02-sdk", "tytul": "SDK, streaming i obsługa błędów", "zadania": [
   ("Czat w terminalu", 40, "`czat.py`: pętla rozmowy z historią wiadomości i system promptem wczytanym z pliku.",
    [("Anthropic Python SDK", "https://github.com/anthropics/anthropic-sdk-python"), ("OpenAI Python SDK", "https://github.com/openai/openai-python")]),
   ("Streaming", 25, "Odpowiedź pojawia się w terminalu na bieżąco.", [("Anthropic: streaming", ANTH), ("OpenAI: streaming", OAI + "guides/streaming-responses")]),
   ("Wspólny interfejs", 45, "`LLMClient` jako `Protocol` z metodą `complete(messages, **opcje)`. Dwie implementacje (Anthropic, OpenAI) wybierane zmienną `LLM_PROVIDER`.",
    [("typing.Protocol", PYDOC + "library/typing.html#typing.Protocol")]),
   ("Błędy i limity", 30, "Ponawianie z backoff przy 429 i 5xx (tenacity), timeout, logowanie zużycia tokenów na każde wywołanie.",
    [("tenacity", "https://tenacity.readthedocs.io/")]),
  ]},
  {"id": "pe", "katalog": "03-prompty", "tytul": "Prompt engineering z pomiarem", "zadania": [
   ("Techniki", 40, "Przeczytaj przewodnik prompt engineering: jasne instrukcje, przykłady (few-shot), tagi XML, rozumowanie krok po kroku.",
    [("Anthropic: prompt engineering", ANTH), ("OpenAI: prompting", OAI + "guides/prompt-engineering")]),
   ("Zbiór testowy", 40, "Klasyfikator zgłoszeń klienta: kategorie reklamacja, zwrot, pytanie, spam. Przygotuj `zgloszenia.jsonl` z 40 przykładami i etykietami (możesz wygenerować modelem, ale sprawdź każdy).", []),
   ("4 wersje promptu", 60, "`ewaluuj.py` liczy accuracy. Wersje: v1 zero-shot, v2 z opisem kategorii, v3 few-shot, v4 z rozumowaniem. Tabela wyników i kosztów w `notatki.md`.", []),
  ]},
  {"id": "so", "katalog": "04-structured-output", "tytul": "Structured output i Pydantic", "zadania": [
   ("Ekstrakcja ofert pracy", 60,
    "Z 15 ogłoszeń (skopiuj z Just Join IT) wyciągnij `OfertaPracy(stanowisko, firma, widelki_min, widelki_max, lokalizacja, technologie, seniority)` przez structured output. Waliduj Pydantic i ponów zapytanie, gdy walidacja nie przejdzie.",
    [("Anthropic: structured outputs / tool use", ANTH), ("OpenAI: structured outputs", OAI + "guides/structured-outputs"), ("instructor", "https://python.useinstructor.com/")]),
   ("Analiza w SQL", 30, "Zapisz oferty do Postgresa i jednym zapytaniem wypisz 10 najczęstszych technologii.", []),
  ]},
  {"id": "m4p", "katalog": "05-projekt-czat", "tytul": "Projekt modułu: LLM w API asystenta", "projekt": True, "zadania": [
   ("Czat ze streamingiem", 50, "W `projekty/asystent` dodaj `POST /czat` ze streamingiem (`StreamingResponse`) i historią rozmowy.",
    [("StreamingResponse", "https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse")]),
   ("Podsumowanie dokumentu", 35, "`POST /dokumenty/{id}/podsumowanie` zwraca `Podsumowanie(tldr, kluczowe_punkty, tagi)`.", []),
   ("Czat w UI i testy", 40, "Czat w Streamlit (`st.chat_message`, streaming). Testy endpointów z podstawionym sztucznym `LLMClient`.",
    [("Streamlit: chat app", "https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps")]),
  ]},
 ]
},
{
 "id": "m5", "kod": "5", "katalog": "05-rag", "nazwa": "RAG, embeddingi i bazy wektorowe",
 "umiejetnosci": "#4 RAG, #5 embeddingi i bazy wektorowe, #15 LangChain/LlamaIndex", "tag": "must-have",
 "opis": "Asystent odpowiadający na pytania o Kodeks pracy z cytatami. Każdą zmianę mierzysz.",
 "efekt": "PROJEKT 1: Asystent prawa pracy (RAG)",
 "lekcje": [
  {"id": "emb", "katalog": "01-embeddingi", "tytul": "Embeddingi i wyszukiwanie semantyczne", "zadania": [
   ("Teoria", 25, "Czym są embeddingi i jak mierzy się podobieństwo.", [("Sentence Transformers", "https://sbert.net/"), ("OpenAI: embeddings", OAI + "guides/embeddings")]),
   ("Korpus: Kodeks pracy", 50, "Pobierz tekst jednolity Kodeksu pracy (PDF z ISAP), wyciągnij tekst (pypdf) i podziel na artykuły wyrażeniem regularnym `Art. \\d+`. Zapisz `artykuly.jsonl` (numer, dział, treść).",
    [("ISAP: Kodeks pracy", "https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19740240141"), ("pypdf", "https://pypdf.readthedocs.io/")]),
   ("Wyszukiwarka", 45, "Embeddingi artykułów modelem `paraphrase-multilingual-MiniLM-L12-v2` i wyszukiwanie top-5 przez `top_k_podobnych` z modułu 2.",
    [("Model na Hugging Face", "https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")]),
   ("Pomiar trafności", 40, "`pytania.jsonl`: 25 pytań z numerem właściwego artykułu. Policz hit@5 i MRR. To Twój punkt odniesienia na cały moduł.",
    [("MRR", "https://en.wikipedia.org/wiki/Mean_reciprocal_rank")]),
  ]},
  {"id": "vdb", "katalog": "02-bazy-wektorowe", "tytul": "pgvector i Qdrant", "zadania": [
   ("pgvector", 60, "Obraz `pgvector/pgvector:pg16` w docker compose asystenta. Tabela `fragmenty(id, dokument_id, tresc, embedding vector(384), metadane jsonb)` z indeksem HNSW.",
    [("pgvector", "https://github.com/pgvector/pgvector"), ("pgvector-python", "https://github.com/pgvector/pgvector-python")]),
   ("Filtry po metadanych", 30, "Wyszukiwanie z filtrem po dziale kodeksu. Porównaj hit@5 z wersją NumPy.", []),
   ("Qdrant dla porównania", 35, "Ta sama kolekcja w Qdrant (Docker). W `notatki.md` 5 zdań: kiedy pgvector, a kiedy osobna baza wektorowa.",
    [("Qdrant quickstart", "https://qdrant.tech/documentation/quickstart/")]),
  ]},
  {"id": "rag", "katalog": "03-rag", "tytul": "RAG: chunking, hybryda, reranking, cytaty", "zadania": [
   ("Chunking", 50, "Porównaj 3 strategie: po artykule, stałe 500 tokenów z zakładką 50, podział rekurencyjny. Zmierz hit@5 dla każdej.",
    [("Pinecone: chunking strategies", "https://www.pinecone.io/learn/chunking-strategies/")]),
   ("Wyszukiwanie hybrydowe", 55, "BM25 (`rank_bm25` lub full-text search w Postgresie) połączone z wektorami przez Reciprocal Rank Fusion. Zmierz.",
    [("rank_bm25", "https://github.com/dorianbrown/rank_bm25"), ("RRF", "https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf")]),
   ("Reranking", 40, "Cross-encoder `BAAI/bge-reranker-v2-m3` przestawia top-20 i zostawia top-5. Zmierz.",
    [("bge-reranker-v2-m3", "https://huggingface.co/BAAI/bge-reranker-v2-m3")]),
   ("Generowanie z cytatami", 50, "Prompt z kontekstem: odpowiedź cytuje artykuły jako `[Art. 152]` i odmawia, gdy odpowiedzi nie ma w kontekście.",
    [("Anthropic: citations", ANTH)]),
   ("Tabela wyników", 20, "Tabela wszystkich wariantów (hit@5, MRR, czas) w `notatki.md` i wybór wersji do projektu.", []),
  ]},
  {"id": "fw", "katalog": "04-frameworki", "tytul": "LlamaIndex i LangChain", "zadania": [
   ("LlamaIndex", 50, "Odtwórz pipeline w LlamaIndex: ingest i query engine na tych samych artykułach.", [("LlamaIndex: starter", "https://docs.llamaindex.ai/en/stable/getting_started/starter_example/")]),
   ("LangChain", 45, "To samo w LangChain (retriever + model). Zmierz hit@5 obu.", [("LangChain: RAG tutorial", "https://python.langchain.com/docs/tutorials/rag/")]),
   ("Wnioski", 15, "W `notatki.md`: co framework ukrył, co zyskałeś, czego brakowało. To częste pytanie na rozmowie.", []),
  ]},
  {"id": "m5p", "katalog": "05-projekt-rag", "tytul": "PROJEKT 1: Asystent prawa pracy", "projekt": True, "zadania": [
   ("Endpoint pytań", 70, "`POST /pytanie` zwraca odpowiedź i źródła. Dodanie dokumentu automatycznie tnie go na fragmenty i liczy embeddingi.", []),
   ("UI z cytatami", 45, "W Streamlit pod odpowiedzią rozwijane źródła z treścią artykułu.", []),
   ("README do portfolio", 40, "Problem, architektura (mermaid), wyniki wyszukiwania z tabeli, 5 przykładowych pytań, jak uruchomić. Przenieś projekt do osobnego publicznego repo `asystent-prawa-pracy`.", []),
  ]},
 ]
},
{
 "id": "m6", "kod": "6", "katalog": "06-ewaluacja-agenci", "nazwa": "Ewaluacja i agenci (LangGraph, MCP)",
 "umiejetnosci": "#6 evals, #7 agenci i tool calling, #15 LangGraph", "tag": "must-have",
 "opis": "Evals są w 56% ofert, agenci w 50%. Najmocniejszy wyróżnik juniora.",
 "efekt": "Ewaluacja projektu 1 i PROJEKT 2: agent analizujący dane przez SQL",
 "lekcje": [
  {"id": "eval", "katalog": "01-ewaluacja", "tytul": "Ewaluacja asystenta RAG", "zadania": [
   ("Jak oceniać aplikacje LLM", 35, "Metryki RAG (faithfulness, answer relevancy, context precision) i pułapki LLM-as-judge.",
    [("Ragas: metrics", "https://docs.ragas.io/en/stable/concepts/metrics/"), ("Hamel Husain: Your AI product needs evals", "https://hamel.dev/blog/posts/evals/")]),
   ("Zbiór ewaluacyjny", 50, "`evals/dataset.jsonl`: 40 pytań z wzorcową odpowiedzią i artykułami, w tym 5 spoza zakresu, na które asystent powinien odmówić.", []),
   ("Własny runner", 60, "`evals/run.py`: hit@5, wierność odpowiedzi (LLM-as-judge z rubryką 1–5), poprawna odmowa. Wyniki zapisuje do `evals/wyniki/<data>.json` i drukuje tabelę.", []),
   ("Ragas lub DeepEval", 40, "Ta sama ewaluacja w gotowym narzędziu. Porównaj z własnym judge.",
    [("Ragas", "https://docs.ragas.io/"), ("DeepEval", "https://deepeval.com/docs/getting-started")]),
   ("Evals w CI", 20, "`make eval` i workflow uruchamiany ręcznie (workflow_dispatch). Wynik w README projektu 1.", []),
  ]},
  {"id": "tools", "katalog": "02-tool-calling", "tytul": "Tool calling od zera", "zadania": [
   ("Teoria", 25, "Jak model wywołuje narzędzia i jak wygląda pętla.", [("Anthropic: tool use", ANTH), ("OpenAI: function calling", OAI + "guides/function-calling")]),
   ("Pętla bez frameworka", 60, "Narzędzia `kalkulator(wyrazenie)`, `szukaj_w_kodeksie(zapytanie)` (Twój retriever) i `dni_robocze(od, do)`. Model sam wybiera narzędzia, najwyżej 6 kroków.", []),
   ("Błędy i logi", 30, "Błąd narzędzia wraca do modelu jako wynik. Każdy krok jest logowany (narzędzie, argumenty, czas).", []),
  ]},
  {"id": "agent", "katalog": "03-langgraph", "tytul": "Agent w LangGraph", "zadania": [
   ("LangGraph", 50, "Quickstart, a potem przepisz pętlę z poprzedniej lekcji na `StateGraph`.", [("LangGraph docs", "https://langchain-ai.github.io/langgraph/")]),
   ("Kalkulator urlopu", 60, "Agent liczy wymiar urlopu według Kodeksu pracy, cytuje artykuł i dopytuje o brakujące dane (human-in-the-loop).",
    [("Human-in-the-loop", "https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/")]),
   ("Pamięć i limity", 25, "Checkpointer do pamięci rozmowy i limit kroków.", [("Persistence", "https://langchain-ai.github.io/langgraph/concepts/persistence/")]),
  ]},
  {"id": "mcp", "katalog": "04-mcp", "tytul": "Własny serwer MCP", "zadania": [
   ("MCP", 25, "Czym jest Model Context Protocol i jak działa serwer w Pythonie.", [("MCP: introduction", "https://modelcontextprotocol.io/introduction"), ("MCP Python SDK", "https://github.com/modelcontextprotocol/python-sdk")]),
   ("Serwer `kodeks-mcp`", 60, "Narzędzia `szukaj_artykulu(zapytanie)` i `pobierz_artykul(numer)`. Podłącz do Claude Code (`claude mcp add`) i zadaj pytanie o urlop.",
    [("Claude Code: MCP", "https://docs.anthropic.com/en/docs/claude-code/mcp")]),
  ]},
  {"id": "m6p", "katalog": "05-projekt-agent", "tytul": "PROJEKT 2: Agent SQL do analizy danych", "projekt": True, "zadania": [
   ("Bezpieczne narzędzia", 50, "Na bazie taxi z modułu 2: `lista_tabel`, `opis_tabeli`, `wykonaj_zapytanie` (tylko SELECT, użytkownik bazy tylko do odczytu, limit wierszy, timeout).", []),
   ("Agent", 80, "LangGraph: pytanie, plan, SQL, poprawianie błędów SQL, odpowiedź z tabelą wyników.", []),
   ("Evals agenta", 55, "25 pytań z oczekiwanym wynikiem zapytania. Metryka: odsetek poprawnych wyników.", []),
   ("API i UI", 60, "FastAPI + Streamlit, kroki agenta widoczne w UI.", []),
   ("README", 30, "Osobne publiczne repo `agent-sql`, README jak w projekcie 1.", []),
  ]},
 ]
},
{
 "id": "m7", "kod": "7", "katalog": "07-chmura-llmops", "nazwa": "Chmura, LLMOps i bezpieczeństwo",
 "umiejetnosci": "#14 Azure lub AWS, #22 obserwowalność, #26 bezpieczeństwo LLM",
 "opis": "Jedna chmura, dobrze. Wybieramy Azure, bo w polskich ofertach AI pojawia się najczęściej.",
 "efekt": "Oba projekty wdrożone publicznie z monitoringiem",
 "lekcje": [
  {"id": "cloud", "katalog": "01-azure", "tytul": "Azure: kontenery i modele", "zadania": [
   ("Konto i budżet", 30, "Konto Azure (darmowe lub studenckie). Najpierw ustaw budżet i alert kosztów.",
    [("Azure free account", "https://azure.microsoft.com/free/"), ("Cost budgets", "https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets")]),
   ("Container Apps", 60, "Quickstart Azure Container Apps: wdróż obraz z Azure Container Registry.",
    [("Container Apps quickstart", "https://learn.microsoft.com/azure/container-apps/quickstart-portal")]),
   ("Model w Azure", 50, "Wdróż model w Azure AI Foundry (Azure OpenAI) i dodaj trzecią implementację `LLMClient`.",
    [("Azure OpenAI quickstart", "https://learn.microsoft.com/azure/ai-services/openai/quickstart")]),
   ("Wdrożenie projektu 1", 80, "Asystent w Container Apps, Postgres Flexible Server z pgvector, sekrety w ustawieniach aplikacji. Publiczny link w README.",
    [("pgvector w Azure", "https://learn.microsoft.com/azure/postgresql/flexible-server/how-to-use-pgvector")]),
  ]},
  {"id": "obs", "katalog": "02-langfuse", "tytul": "Obserwowalność w Langfuse", "zadania": [
   ("Tracing", 55, "Langfuse (chmura w darmowym planie lub docker compose): trace każdego zapytania RAG i kroku agenta, koszt i czas.",
    [("Langfuse: get started", "https://langfuse.com/docs/get-started")]),
   ("Wersje promptów", 30, "Prompty w Langfuse. Porównaj 2 wersje na swoich evals.", [("Prompt management", "https://langfuse.com/docs/prompts/get-started")]),
  ]},
  {"id": "safe", "katalog": "03-bezpieczenstwo", "tytul": "Bezpieczeństwo aplikacji LLM", "zadania": [
   ("OWASP Top 10 for LLM", 30, "Przeczytaj listę i zanotuj, które punkty dotyczą Twoich projektów.", [("OWASP GenAI", "https://genai.owasp.org/llm-top-10/")]),
   ("Atakuj własne projekty", 50, "15 ataków: prompt injection ukryty w dokumencie, wyciągnięcie system promptu, próba zapisu do bazy przez agenta SQL. Zapisz wyniki.", []),
   ("Zabezpieczenia", 50, "Oddzielenie instrukcji od danych, walidacja wejścia, użytkownik bazy tylko do odczytu, maskowanie PESEL i e-maili w logach. Powtórz ataki.",
    [("Microsoft Presidio", "https://microsoft.github.io/presidio/")]),
  ]},
  {"id": "m7p", "katalog": "04-projekt-wdrozenie", "tytul": "Projekt modułu: oba projekty w chmurze", "projekt": True, "zadania": [
   ("Wdrożenie projektu 2", 60, "Agent SQL w Container Apps, z limitem zapytań na IP. Link w README.", []),
   ("Automatyczne wdrażanie", 40, "GitHub Actions wdraża po merge do `main`.", [("Container Apps + GitHub Actions", "https://learn.microsoft.com/azure/container-apps/github-actions")]),
  ]},
 ]
},
{
 "id": "m8", "kod": "8", "katalog": "08-ml-powtorka", "nazwa": "ML i matematyka (powtórka pod rozmowy)",
 "umiejetnosci": "#13 ML, #17 PyTorch, #18 Hugging Face, #20 matematyka, #24 transformery",
 "opis": "Znasz to i masz projekty ML. Tu tylko odświeżasz pod pytania rekrutacyjne. Quiz 4/5 = idziesz dalej.",
 "efekt": "Twój istniejący projekt ML dopracowany do portfolio",
 "lekcje": [
  {"id": "mlr", "katalog": "01-ml-quizy", "tytul": "Klasyczne ML: szybki przegląd", "zadania": [
   ("Quizy z Tutora", 40, "W aplikacji zrób quizy tej lekcji. Tematy: bias-variance, data leakage, metryki (precision, recall, F1, AUC), walidacja krzyżowa, drzewa i boosting, regularyzacja. Przy wyniku poniżej 4/5 przeczytaj właściwy rozdział.",
    [("Google ML Crash Course", "https://developers.google.com/machine-learning/crash-course"), ("scikit-learn: model evaluation", "https://scikit-learn.org/stable/modules/model_evaluation.html")]),
   ("Wyjaśnij na głos", 30, "Tryb „Pytanie jak na rozmowie” w Tutorze, 5 pytań z ML. Celuj w ocenę 4/5.", []),
  ]},
  {"id": "mat", "katalog": "02-matematyka", "tytul": "Matematyka pod rozmowy", "zadania": [
   ("Na kartce", 40, "Policz ręcznie gradient MSE dla regresji liniowej, wyprowadź podobieństwo kosinusowe z iloczynu skalarnego, policz twierdzenie Bayesa na przykładzie testu medycznego.",
    [("3Blue1Brown: linear algebra", "https://www.3blue1brown.com/topics/linear-algebra")]),
   ("Quiz", 20, "Quiz z Tutora z tej lekcji.", []),
  ]},
  {"id": "dl", "katalog": "03-transformery", "tytul": "PyTorch i transformery", "zadania": [
   ("Attention od środka", 60, "Obejrzyj „Let's build GPT” Karpathy'ego (do części o self-attention) albo przeczytaj The Illustrated Transformer.",
    [("Karpathy: Zero to Hero", "https://karpathy.ai/zero-to-hero.html"), ("The Illustrated Transformer", "https://jalammar.github.io/illustrated-transformer/")]),
   ("Self-attention w PyTorch", 50, "Napisz jedną głowicę self-attention i porównaj wynik z `nn.MultiheadAttention` na losowych danych.",
    [("nn.MultiheadAttention", "https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html")]),
   ("Hugging Face lokalnie", 35, "Tokenizer i model embeddingów z Hub lokalnie. Porównaj tokenizację polskiego tekstu w 2 modelach.",
    [("Transformers: quick tour", "https://huggingface.co/docs/transformers/quicktour")]),
  ]},
  {"id": "mlp", "katalog": "04-projekt-ml", "tytul": "Projekt modułu: Twój projekt ML do portfolio", "projekt": True, "zadania": [
   ("README", 50, "Wybierz najlepszy ze swoich projektów ML. README: problem, dane, podejście, metryki w tabeli, wnioski, jak uruchomić.", []),
   ("Model jako usługa", 60, "Opakuj model w FastAPI i Dockerfile (wzorce z modułu 3), dodaj test i CI.", []),
  ]},
 ]
},
{
 "id": "m9", "kod": "9", "katalog": "09-rozszerzenia", "nazwa": "Rozszerzenia",
 "umiejetnosci": "#21 fine-tuning, #23 Databricks, #25 Kubernetes, #30 Ollama i vLLM",
 "opis": "Przewaga w CV. Databricks często pojawia się w polskich bankach i korporacjach.",
 "efekt": "Fine-tuning małego modelu, podstawy Databricks i Kubernetes",
 "lekcje": [
  {"id": "ft", "katalog": "01-fine-tuning", "tytul": "Fine-tuning z LoRA", "zadania": [
   ("Kiedy fine-tuning, a kiedy RAG", 30, "Przeczytaj i zapisz 5 zasad wyboru.", [("Hugging Face: LLM course", "https://huggingface.co/learn/llm-course")]),
   ("QLoRA w Colabie", 90, "Dotrenuj mały model (np. Qwen2.5-0.5B-Instruct) na klasyfikacji zgłoszeń z modułu 4. Rozszerz zbiór do 300 przykładów.",
    [("PEFT: LoRA", "https://huggingface.co/docs/peft/main/en/developer_guides/lora"), ("TRL SFTTrainer", "https://huggingface.co/docs/trl/sft_trainer"), ("Google Colab", "https://colab.research.google.com/")]),
   ("Porównanie", 30, "Fine-tuning vs few-shot z modułu 4: accuracy, koszt, czas odpowiedzi. Tabela w README.", []),
  ]},
  {"id": "local", "katalog": "02-modele-lokalne", "tytul": "Ollama i vLLM", "zadania": [
   ("Ollama", 40, "Uruchom model lokalnie i dodaj czwartą implementację `LLMClient`. Puść evals asystenta i porównaj.", [("Ollama", "https://ollama.com/"), ("Ollama API", "https://github.com/ollama/ollama/blob/main/docs/api.md")]),
   ("vLLM", 45, "vLLM w Colabie z API zgodnym z OpenAI. Zmierz przepustowość dla 50 równoległych zapytań (wzorzec z py3).", [("vLLM quickstart", "https://docs.vllm.ai/en/latest/getting_started/quickstart.html")]),
  ]},
  {"id": "dbx", "katalog": "03-databricks", "tytul": "Databricks i PySpark", "zadania": [
   ("Databricks Free Edition", 50, "Załóż konto, wczytaj dane taxi do tabeli Delta.", [("Databricks Free Edition", "https://docs.databricks.com/aws/en/getting-started/free-edition")]),
   ("PySpark", 50, "Te same agregacje co w pandas (moduł 2) w PySpark. Notatka: różnice w API.", [("PySpark quickstart", "https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html")]),
  ]},
  {"id": "k8s", "katalog": "04-kubernetes", "tytul": "Kubernetes: podstawy", "zadania": [
   ("Kubernetes Basics", 50, "Tutorial na lokalnym klastrze kind lub minikube.", [("Kubernetes Basics", "https://kubernetes.io/docs/tutorials/kubernetes-basics/"), ("kind", "https://kind.sigs.k8s.io/")]),
   ("API na klastrze", 60, "Deployment, Service, ConfigMap, Secret i readiness probe dla asystenta.", [("Deployments", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/")]),
  ]},
 ]
},
{
 "id": "r", "kod": "R", "katalog": "R-rozmowy", "nazwa": "Rozmowy i portfolio", "rownolegly": True,
 "umiejetnosci": "algorytmy, system design, CV, rozmowa behawioralna",
 "opis": "Po ukończeniu modułu 2 aplikacja co wtorek i piątek sama podsuwa tę ścieżkę zamiast głównej.",
 "efekt": "Pewność na rozmowie technicznej i HR",
 "lekcje": [
  {"id": "dsa", "katalog": "01-algorytmy", "tytul": "Algorytmy w Pythonie (LeetCode)", "zadania": [
   ("Arrays & Hashing", 85, "Contains Duplicate, Valid Anagram, Two Sum, Group Anagrams, Top K Frequent Elements, Product of Array Except Self, Longest Consecutive Sequence.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Two Pointers", 85, "Valid Palindrome, Two Sum II, 3Sum, Container With Most Water.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Sliding Window", 85, "Best Time to Buy and Sell Stock, Longest Substring Without Repeating Characters, Longest Repeating Character Replacement, Permutation in String.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Stack", 85, "Valid Parentheses, Min Stack, Evaluate Reverse Polish Notation, Daily Temperatures.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Binary Search", 85, "Binary Search, Search a 2D Matrix, Koko Eating Bananas, Search in Rotated Sorted Array.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Linked List", 85, "Reverse Linked List, Merge Two Sorted Lists, Linked List Cycle, Remove Nth Node From End.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Trees", 85, "Invert Binary Tree, Maximum Depth, Same Tree, Binary Tree Level Order Traversal, Validate BST.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Heap", 85, "Kth Largest Element in a Stream, Last Stone Weight, K Closest Points to Origin.", [("heapq", PYDOC + "library/heapq.html")]),
   ("Graphs", 85, "Number of Islands, Clone Graph, Rotting Oranges, Course Schedule.", [("NeetCode roadmap", "https://neetcode.io/roadmap")]),
   ("Powtórka na czas", 85, "Wylosuj 4 rozwiązane zadania i rozwiąż je od zera, każde w 20 minut, mówiąc na głos.", []),
  ]},
  {"id": "sd", "katalog": "02-system-design", "tytul": "System design aplikacji AI", "zadania": [
   ("Podstawy", 60, "Rozdziały o wymaganiach i architekturze systemów ML oraz wzorce aplikacji LLM.", [("Chip Huyen: Building LLM applications", "https://huyenchip.com/2023/04/11/llm-engineering.html"), ("Chip Huyen: AI Engineering (książka)", "https://huyenchip.com/books/")]),
   ("Asystent RAG dla firmy", 60, "Zaprojektuj asystenta dla 10 tys. pracowników: wymagania, architektura (diagram), koszt miesięczny, opóźnienie, skalowanie, monitoring, bezpieczeństwo. Wyjaśnij to w 10 minut na głos.", []),
   ("Wyszukiwarka ofert z AI", 60, "Drugi projekt systemu: dopasowanie CV do ofert pracy. Ta sama struktura odpowiedzi.", []),
  ]},
  {"id": "qa", "katalog": "03-pytania", "tytul": "Pytania techniczne", "zadania": [
   ("LLM i RAG", 45, "Tutor, tryb „Pytanie jak na rozmowie”, 10 pytań z modułów 4–6.", []),
   ("Python i backend", 45, "10 pytań z modułów 1–3.", []),
   ("Twoje projekty", 45, "Opowiedz o każdym projekcie w 3 minuty: problem, decyzje, wyniki, co zrobiłbyś inaczej.", []),
  ]},
  {"id": "cv", "katalog": "04-cv", "tytul": "CV, GitHub i LinkedIn", "zadania": [
   ("CV", 60, "Jedna strona. Na górze projekty z linkami i liczbami (np. hit@5 0,86, 40 testów ewaluacyjnych). Potem umiejętności zgodne z ofertami.", [("Szablon: Jake's Resume", "https://www.overleaf.com/latex/templates/jakes-resume/syzfjbzwjncs")]),
   ("GitHub", 30, "README profilu, przypięte 3 repo z opisem i demo.", [("Profile README", "https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme")]),
   ("LinkedIn", 30, "Nagłówek „Junior AI Engineer | Python, RAG, LLM”, sekcja projektów, post o projekcie 1.", []),
  ]},
  {"id": "beh", "katalog": "05-behawioralne", "tytul": "Rozmowa behawioralna", "zadania": [
   ("6 historii STAR", 50, "Tematy: trudny problem techniczny, porażka, szybka nauka nowej rzeczy, konflikt, inicjatywa, presja czasu.", [("Metoda STAR", "https://www.themuse.com/advice/star-interview-method")]),
   ("Autoprezentacja", 30, "2 minuty po polsku i po angielsku: kim jesteś, dlaczego AI, co zbudowałeś. Nagraj się.", []),
  ]},
  {"id": "mock", "katalog": "06-proby", "tytul": "Próbne rozmowy", "zadania": [
   ("Symulacja 1", 60, "Tutor: 5 pytań technicznych z oceną, potem 1 zadanie algorytmiczne na czas.", []),
   ("Symulacja 2", 60, "Tutor: system design + pytania o Twoje projekty.", []),
   ("Rozmowa z człowiekiem", 60, "Pramp albo znajomy programista. Poproś o szczerą ocenę.", [("Pramp", "https://www.pramp.com/")]),
  ]},
 ]
},
]
