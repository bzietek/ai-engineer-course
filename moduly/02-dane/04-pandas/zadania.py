"""Lekcja pd: czyszczenie danych NYC Taxi. Opisy zadań są w README.md obok."""

import pandas as pd


def wyczysc(df: pd.DataFrame) -> pd.DataFrame:
    """Kolumny wejściowe: tpep_pickup_datetime, tpep_dropoff_datetime, trip_distance, total_amount.

    Usuwa wiersze z total_amount <= 0, trip_distance == 0 lub > 100, czasem trwania <= 0 lub > 3 h.
    Dodaje: czas_min (float), godzina (0-23, z odbioru), dzien_tygodnia (0 = poniedziałek).
    Zwraca nowy DataFrame z indeksem od 0.
    """
    raise NotImplementedError
