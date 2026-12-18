"""Tests de SCRUM-26. Lancer avec :  python -m pytest test_validation.py"""
from datetime import date

from validation import valider_publication

AUJ = date(2026, 12, 16)


def test_publication_complete_est_valide():
    assert valider_publication("Bases de données", "Examen", date(2026, 12, 20), AUJ) == []


def test_champs_vides_sont_signales():
    erreurs = valider_publication(None, None, None, AUJ)
    assert erreurs == ["Champ obligatoire manquant : module, type, date."]


def test_date_passee_refusee():
    erreurs = valider_publication("Réseaux", "Devoir", date(2026, 12, 10), AUJ)
    assert erreurs == ["La date est déjà passée : choisissez une date à venir."]


def test_date_du_jour_acceptee():
    assert valider_publication("Anglais", "Examen", AUJ, AUJ) == []
