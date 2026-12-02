from zadania import grupuj_po, odwroc_slownik, policz_slowa, splaszcz, top_n, unikalne_w_kolejnosci


def test_policz_slowa():
    assert policz_slowa("Ala ma kota, a kot ma Alę.") == {"ala": 1, "ma": 2, "kota": 1, "a": 1, "kot": 1, "alę": 1}
    assert policz_slowa("") == {}
    assert policz_slowa("Hej! hej? HEJ...") == {"hej": 3}


def test_top_n():
    liczniki = {"b": 2, "a": 2, "c": 5, "d": 1}
    assert top_n(liczniki, 3) == [("c", 5), ("a", 2), ("b", 2)]
    assert top_n(liczniki, 10) == [("c", 5), ("a", 2), ("b", 2), ("d", 1)]
    assert top_n({}, 2) == []


def test_splaszcz():
    assert splaszcz([[1, 2], [3], []]) == [1, 2, 3]
    assert splaszcz([[[1]], [2]]) == [[1], 2]
    assert splaszcz([]) == []


def test_grupuj_po():
    rekordy = [{"miasto": "Kraków", "n": 1}, {"miasto": "Gdańsk", "n": 2}, {"miasto": "Kraków", "n": 3}, {"n": 4}]
    wynik = grupuj_po(rekordy, "miasto")
    assert wynik == {"Kraków": [rekordy[0], rekordy[2]], "Gdańsk": [rekordy[1]]}
    assert list(wynik) == ["Kraków", "Gdańsk"]


def test_odwroc_slownik():
    assert odwroc_slownik({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: "b"}
    assert odwroc_slownik({}) == {}


def test_unikalne_w_kolejnosci():
    assert unikalne_w_kolejnosci([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert unikalne_w_kolejnosci(["b", "a", "b"]) == ["b", "a"]
    assert unikalne_w_kolejnosci([]) == []


def test_odwroc_slownik_dluzsze_klucze():
    assert odwroc_slownik({"ala": 1, "ola": 1}) == {1: ["ala", "ola"]}
    assert odwroc_slownik({"ala": 1, "ola": 1, "ela": 1}) == {1: ["ala", "ola", "ela"]}
    assert odwroc_slownik({"ala": 1, "kot": 2}) == {1: "ala", 2: "kot"}
