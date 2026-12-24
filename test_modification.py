"""Tests de SCRUM-42. Lancer avec :  python -m pytest test_modification.py"""
from datetime import date

import modification


class FausseFeuille:
    def __init__(self, lignes):
        self.lignes = [["classe", "module", "type", "date", "description"]] + lignes

    def get_all_records(self):
        entetes = self.lignes[0]
        return [dict(zip(entetes, l)) for l in self.lignes[1:]]

    def row_values(self, numero):
        return self.lignes[numero - 1]

    def update(self, range_name, values):
        numero = int(range_name.split(":")[0][1:])
        self.lignes[numero - 1][1:5] = values[0]


class FauxClasseur:
    def __init__(self, feuille):
        self.feuille = feuille

    def worksheet(self, nom):
        return self.feuille


def installer(monkeypatch, lignes):
    feuille = FausseFeuille(lignes)
    monkeypatch.setattr(modification, "_classeur", lambda: FauxClasseur(feuille))
    monkeypatch.setattr(modification, "CLASSE", "MGSI3")
    return feuille


def test_liste_seulement_la_classe_avec_numero_de_ligne(monkeypatch):
    installer(monkeypatch, [
        ["MGSI3", "ERP", "Devoir", "2026-12-28", "Étude de cas"],
        ["AUTRE", "X", "Devoir", "2026-12-29", ""],
        ["MGSI3", "BI", "Examen", "2026-12-30", ""],
    ])
    assert [(e["module"], e["ligne"]) for e in modification.lister_echeances()] == [("ERP", 2), ("BI", 4)]


def test_modification_sur_la_meme_ligne_sans_doublon(monkeypatch):
    feuille = installer(monkeypatch, [["MGSI3", "ERP", "Devoir", "2026-12-28", "Étude de cas"]])
    ancienne = modification.lister_echeances()[0]
    assert modification.modifier_echeance(ancienne, "ERP", "Examen", date(2027, 1, 5), " Nouvelle consigne ")
    assert feuille.lignes[1:] == [["MGSI3", "ERP", "Examen", "2027-01-05", "Nouvelle consigne"]]


def test_refus_si_la_ligne_a_change(monkeypatch):
    feuille = installer(monkeypatch, [["MGSI3", "ERP", "Devoir", "2026-12-28", ""]])
    ancienne = modification.lister_echeances()[0]
    feuille.lignes[1] = ["MGSI3", "BI", "Devoir", "2026-12-29", ""]  # quelqu'un a changé la ligne
    assert not modification.modifier_echeance(ancienne, "ERP", "Examen", date(2027, 1, 5), "")
    assert feuille.lignes[1][1] == "BI"
