"""Tests de SCRUM-26. Lancer avec :  python -m pytest test_validation.py"""
from datetime import date, time

from validation import valider_publication

AUJ = date(2026, 12, 16)


def test_publication_complete_est_valide():
    assert valider_publication("Contrôle SQL", "Bases de données", "Contrôle",
                               date(2026, 12, 20), time(10, 0), AUJ) == []


def test_champs_vides_sont_signales():
    erreurs = valider_publication("  ", None, "Examen", None, time(9, 0), AUJ)
    assert erreurs == ["Champ obligatoire manquant : intitulé, module, date."]


def test_date_passee_refusee():
    erreurs = valider_publication("Quiz", "Réseaux", "Contrôle",
                                  date(2026, 12, 10), time(8, 30), AUJ)
    assert erreurs == ["La date est déjà passée : choisissez une date à venir."]


def test_date_du_jour_acceptee():
    assert valider_publication("Oral", "Anglais", "Examen", AUJ, time(11, 0), AUJ) == []
