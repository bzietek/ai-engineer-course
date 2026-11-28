from decimal import Decimal

import pytest
import zadania as z


def test_produkt_to_dataclass():
    p = z.Produkt("kawa", Decimal("20.50"))
    assert p.ilosc == 1
    assert p == z.Produkt("kawa", Decimal("20.50"), 1)


def test_dodaj_i_suma():
    k = z.Koszyk()
    k.dodaj(z.Produkt("kawa", Decimal("20.50")))
    k.dodaj(z.Produkt("mleko", Decimal("3.99"), 2))
    k.dodaj(z.Produkt("kawa", Decimal("20.50")))
    assert len(k) == 4
    assert k.suma() == Decimal("48.98")


def test_usun():
    k = z.Koszyk()
    k.dodaj(z.Produkt("kawa", Decimal("10")))
    k.usun("kawa")
    assert len(k) == 0
    with pytest.raises(z.BrakProduktuError):
        k.usun("kawa")


def test_rabat_abstrakcyjny():
    with pytest.raises(TypeError):
        z.Rabat()


def test_rabaty():
    k = z.Koszyk()
    k.dodaj(z.Produkt("kawa", Decimal("100")))
    assert k.suma(z.RabatProcentowy(15)) == Decimal("85")
    assert k.suma(z.RabatKwotowy(Decimal("30"))) == Decimal("70")
    assert k.suma(z.RabatKwotowy(Decimal("500"))) == Decimal("0")
