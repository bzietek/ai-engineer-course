import pandas as pd
from zadania import wyczysc


def dane():
    t = pd.Timestamp
    return pd.DataFrame({
        "tpep_pickup_datetime": [t("2024-01-01 08:00"), t("2024-01-02 09:00"), t("2024-01-03 10:00"),
                                 t("2024-01-04 11:00"), t("2024-01-05 12:00"), t("2024-01-06 13:00")],
        "tpep_dropoff_datetime": [t("2024-01-01 08:30"), t("2024-01-02 08:50"), t("2024-01-03 14:00"),
                                  t("2024-01-04 11:10"), t("2024-01-05 12:20"), t("2024-01-06 13:15")],
        "trip_distance": [5.0, 2.0, 30.0, 0.0, 3.0, 150.0],
        "total_amount": [25.0, 10.0, 90.0, 8.0, -5.0, 300.0],
    })


def test_filtrowanie():
    wynik = wyczysc(dane())
    assert len(wynik) == 1
    assert list(wynik.index) == [0]


def test_nowe_kolumny():
    wynik = wyczysc(dane())
    wiersz = wynik.iloc[0]
    assert wiersz["czas_min"] == 30.0
    assert wiersz["godzina"] == 8
    assert wiersz["dzien_tygodnia"] == 0


def test_nie_modyfikuje_wejscia():
    df = dane()
    wyczysc(df)
    assert len(df) == 6 and "czas_min" not in df.columns
