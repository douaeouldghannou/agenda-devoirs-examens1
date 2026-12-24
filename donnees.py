
import gspread
import pandas as pd
import streamlit as st
from google.oauth2.service_account import Credentials

CLASSE = "MGSI3"

COLONNES = {
    "modules": ["classe", "module"],
    "echeances": ["classe", "module", "type", "date", "description"],
}

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


@st.cache_resource
def _classeur():
    identifiants = Credentials.from_service_account_info(
        dict(st.secrets["gcp_service_account"]),
        scopes=SCOPES
    )
    client = gspread.authorize(identifiants)
    return client.open(st.secrets["nom_google_sheet"])


def lire(onglet, classe=CLASSE):
    lignes = _classeur().worksheet(onglet).get_all_records()
    df = pd.DataFrame(lignes, columns=COLONNES[onglet])
    return df[df["classe"].astype(str) == str(classe)]

@st.cache_data(ttl=60)
def classes_existantes():
    lignes = _classeur().worksheet("modules").get_all_records()
    df = pd.DataFrame(lignes, columns=COLONNES["modules"])
    return sorted(df["classe"].astype(str).unique())
    
def ajouter(onglet, ligne):
    _classeur().worksheet(onglet).append_row(ligne)


def modifier_module(ancien_nom, nouveau_nom):
    feuille = _classeur().worksheet("modules")
    lignes = feuille.get_all_records()

    for i, ligne in enumerate(lignes, start=2):
        if ligne["classe"] == CLASSE and ligne["module"] == ancien_nom:
            feuille.update_cell(i, 2, nouveau_nom)
            return True

    return False


def supprimer_module(nom_module):
    feuille = _classeur().worksheet("modules")
    lignes = feuille.get_all_records()

    for i, ligne in enumerate(lignes, start=2):
        if ligne["classe"] == CLASSE and ligne["module"] == nom_module:
            feuille.delete_rows(i)
            return True

    return False
def lister_echeances_avec_ligne(classe=CLASSE):
    """Retourne les échéances d'une classe, avec leur numéro de ligne dans le Sheet."""
    valeurs = _classeur().worksheet("echeances").get_all_values()
    resultat = []
    for numero, ligne in enumerate(valeurs[1:], start=2):
        ligne = (ligne + [""] * 5)[:5]
        if ligne[0] == str(classe):
            resultat.append({"ligne": numero, "valeurs": ligne})
    return resultat


def supprimer_echeance(numero_ligne, valeurs_attendues):
    """Supprime la ligne seulement si son contenu est celui attendu."""
    feuille = _classeur().worksheet("echeances")
    actuel = (feuille.row_values(numero_ligne) + [""] * 5)[:5]
    if actuel != list(valeurs_attendues):
        return False
    feuille.delete_rows(numero_ligne)
    return True    
