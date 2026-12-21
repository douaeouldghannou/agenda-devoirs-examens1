"""SCRUM-11 : préparation de la liste des échéances à venir."""
from datetime import date
from typing import Optional

import pandas as pd


def echeances_a_venir(echeances: pd.DataFrame, aujourd_hui: Optional[date] = None) -> pd.DataFrame:
    """Garde les échéances d'aujourd'hui et des jours suivants, triées de la plus proche à la plus lointaine."""
    aujourd_hui = pd.Timestamp(aujourd_hui or date.today())
    df = echeances.copy()
    df["date"] = pd.to_datetime(df["date"].astype(str), errors="coerce")
    df = df[df["date"] >= aujourd_hui]
    return df.sort_values("date").reset_index(drop=True)
