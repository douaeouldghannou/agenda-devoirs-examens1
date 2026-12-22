
"""Tests SCRUM-40 : filtrage des échéances par module."""

import pandas as pd

from filtrage import filtrer_par_module


def test_filtrer_un_module():
    echeances = pd.DataFrame({
        "module": ["CRM", "BI", "CRM", "Big Data"],
        "type": ["Devoir", "Examen", "Examen", "Devoir"],
        "description": ["DS1", "Examen final", "DS2", "TP"],
    })

    resultat = filtrer_par_module(echeances, "CRM")

    assert len(resultat) == 2
    assert all(resultat["module"] == "CRM")


def test_tous_les_modules():
    echeances = pd.DataFrame({
        "module": ["CRM", "BI", "Big Data"],
        "type": ["Devoir", "Examen", "Devoir"],
        "description": ["DS1", "Examen", "TP"],
    })

    resultat = filtrer_par_module(echeances, "Tous les modules")

    assert len(resultat) == 3


def test_module_sans_echeance():
    echeances = pd.DataFrame({
        "module": ["CRM", "BI"],
        "type": ["Devoir", "Examen"],
        "description": ["DS1", "Examen"],
    })

    resultat = filtrer_par_module(echeances, "Java")

    assert resultat.empty
