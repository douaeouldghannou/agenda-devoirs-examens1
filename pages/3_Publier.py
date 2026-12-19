"""SCRUM-25 : formulaire de publication d'une échéance (réservé au délégué)."""
from datetime import date

import streamlit as st

from auth import exiger_connexion                 # fichier de connexion du délégué
from donnees import CLASSE, ajouter, lire          # fichier Google Sheets de l'équipe
from validation import valider_publication         # SCRUM-26

TYPES = ["Devoir", "Examen"]

st.set_page_config(page_title="Publier — ClassPlanner", page_icon="📝", layout="wide")
exiger_connexion()  # seul le délégué connecté voit cette page

st.title("📝 Publier une échéance")

modules = sorted(lire("modules")["module"].tolist())
if not modules:
    st.warning("Aucun module pour la classe. Ajoutez d'abord les modules.")
    st.stop()

with st.form("publication"):
    module = st.selectbox("Module", modules, index=None, placeholder="Choisir un module")
    type_eval = st.radio("Type", TYPES, index=None, horizontal=True)
    date_eval = st.date_input("Date", value=None, format="DD/MM/YYYY")
    description = st.text_area("Description", placeholder="Ex. : chapitres 1 à 3, calculatrice autorisée")
    publier = st.form_submit_button("Publier")

if publier:
    erreurs = valider_publication(module, type_eval, date_eval)
    if erreurs:
        for erreur in erreurs:
            st.error(erreur)
    else:
        ajouter("echeances", [CLASSE, module, type_eval, date_eval.isoformat(), description.strip()])
        st.success("Échéance publiée pour toute la classe.")

st.divider()
st.subheader("Échéances à venir")

echeances = lire("echeances")
a_venir = echeances[echeances["date"].astype(str) >= date.today().isoformat()].sort_values("date")

if a_venir.empty:
    st.info("Aucune échéance prévue.")
else:
    st.dataframe(
        a_venir[["date", "module", "type", "description"]],
        hide_index=True,
        width="stretch",
    )
