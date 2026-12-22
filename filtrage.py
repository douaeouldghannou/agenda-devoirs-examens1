"""SCRUM-12 : filtrage des échéances par module."""

import pandas as pd


def filtrer_par_module(echeances: pd.DataFrame, module: str) -> pd.DataFrame:
    """Filtre les échéances selon le module choisi."""

    df = echeances.copy()

    if module == "Tous les modules":
        return df.reset_index(drop=True)

    return df[df["module"] == module].reset_index(drop=True)