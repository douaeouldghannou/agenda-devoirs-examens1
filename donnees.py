import gspread
import pandas as pd
import streamlit as st
from google.oauth2.service_account import Credentials

CLASSE = "MGSI3"  # nom de la classe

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
        dict(st.secrets["gcp_service_account"]), scopes=SCOPES
    )
    client = gspread.authorize(identifiants)
    return client.open(st.secrets["nom_google_sheet"])


def lire(onglet):
    lignes = _classeur().worksheet(onglet).get_all_records()
    df = pd.DataFrame(lignes, columns=COLONNES[onglet])
    return df[df["classe"] == CLASSE]


def ajouter(onglet, ligne):
    _classeur().worksheet(onglet).append_row(ligne)
