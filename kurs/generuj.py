"""Generuje kurs/kurs.json oraz README.md modułów i lekcji z kurs/kurs.py.

Uruchom z katalogu głównego repo: `uv run python kurs/generuj.py`
Istniejące pliki z kodem (zadania.py, testy) nie są nadpisywane.
"""

import json
import math
from pathlib import Path

from kurs import MODULY

ROOT = Path(__file__).resolve().parent.parent
MIN_NA_ZADANIA = 70  # 100 min dziennie = 15 min quizu + 70 min zadań + 15 min notatki i commit


def lekcja_json(modul: dict, lekcja: dict) -> dict:
    zadania = [
        {"tytul": t, "min": m, "opis": o, "linki": [list(link) for link in linki]}
        for (t, m, o, linki) in lekcja["zadania"]
    ]
    return {
        "id": lekcja["id"],
        "tytul": lekcja["tytul"],
        "projekt": lekcja.get("projekt", False),
        "folder": f"moduly/{modul['katalog']}/{lekcja['katalog']}",
        "zadania": zadania,
    }


def readme_lekcji(modul: dict, lekcja: dict, lj: dict) -> str:
    suma = sum(z["min"] for z in lj["zadania"])
    linie = [
        f"# {lekcja['tytul']}",
        "",
        f"Moduł {modul['kod']}: {modul['nazwa']} · około {suma} min "
        f"({math.ceil(suma / MIN_NA_ZADANIA)} {'dzień' if math.ceil(suma / MIN_NA_ZADANIA) == 1 else 'dni'} nauki)",
        "",
        "Rób zadania po kolei. Odhaczaj je w aplikacji, a postęp i powtórki policzą się same.",
        "",
    ]
    for i, z in enumerate(lj["zadania"], 1):
        linie += [f"## Zadanie {i}: {z['tytul']} (~{z['min']} min)", "", z["opis"], ""]
        if z["linki"]:
            linie.append("Materiały:")
            linie += [f"- [{n}]({u})" for n, u in z["linki"]]
            linie.append("")
    linie += [
        "## Jak sprawdzić",
        "",
        "- Jeśli w folderze jest `test_zadania.py`: `uv run pytest " + lj["folder"] + "`",
        "- W Claude Code: `/sprawdz " + lj["folder"] + "` (przegląd kodu jak na code review)",
        "- Utknąłeś? `/podpowiedz " + lekcja["id"] + "` daje podpowiedź bez gotowego rozwiązania.",
        "",
    ]
    return "\n".join(linie)


def main() -> None:
    dane = []
    for m in MODULY:
        mj = {k: m.get(k) for k in ("id", "kod", "nazwa", "umiejetnosci", "tag", "opis", "efekt")}
        mj["rownolegly"] = m.get("rownolegly", False)
        mj["lekcje"] = []
        mod_dir = ROOT / "moduly" / m["katalog"]
        mod_dir.mkdir(parents=True, exist_ok=True)
        spis = [f"# Moduł {m['kod']}: {m['nazwa']}", "", m["opis"], "",
                f"Umiejętności z ofert pracy: {m['umiejetnosci']}", "", f"Efekt: {m['efekt']}", "", "## Lekcje", ""]
        for lekcja in m["lekcje"]:
            lj = lekcja_json(m, lekcja)
            mj["lekcje"].append(lj)
            d = ROOT / lj["folder"]
            d.mkdir(parents=True, exist_ok=True)
            (d / "README.md").write_text(readme_lekcji(m, lekcja, lj), encoding="utf-8")
            spis.append(f"- [{lekcja['tytul']}]({lekcja['katalog']}/README.md)")
        (mod_dir / "README.md").write_text("\n".join(spis) + "\n", encoding="utf-8")
        dane.append(mj)
    (ROOT / "kurs" / "kurs.json").write_text(json.dumps(dane, ensure_ascii=False, indent=1), encoding="utf-8")
    n_lekcji = sum(len(m["lekcje"]) for m in dane)
    minuty = sum(z["min"] for m in dane for lekcja in m["lekcje"] for z in lekcja["zadania"])
    print(f"{len(dane)} modułów, {n_lekcji} lekcji, {minuty} min zadań (~{math.ceil(minuty / MIN_NA_ZADANIA)} dni)")


if __name__ == "__main__":
    main()
