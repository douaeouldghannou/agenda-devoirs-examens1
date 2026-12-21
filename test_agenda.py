"""Tests de SCRUM-11. Lancer avec :  python -m pytest test_agenda.py"""
from datetime import date

import pandas as pd

from agenda import echeances_a_venir

AUJ = date(2026, 12, 20)


def tableau(lignes):
    return pd.DataFrame(lignes, columns=["classe", "module", "type", "date", "description"])


def test_tri_de_la_plus_proche_a_la_plus_lointaine():
    df = tableau([
        ["MGSI3", "ERP", "Devoir", "2026-12-28", ""],
        ["MGSI3", "BI", "Devoir", "2026-12-21", ""],
        ["MGSI3", "Gestion de projet", "Examen", "2026-12-25", ""],
    ])
    assert echeances_a_venir(df, AUJ)["module"].tolist() == ["BI", "Gestion de projet", "ERP"]


def test_echeances_passees_masquees():
    df = tableau([
        ["MGSI3", "BI", "Devoir", "2026-12-10", ""],
        ["MGSI3", "ERP", "Devoir", "2026-12-20", ""],
    ])
    assert echeances_a_venir(df, AUJ)["module"].tolist() == ["ERP"]


def test_aucune_echeance():
    assert echeances_a_venir(tableau([]), AUJ).empty
