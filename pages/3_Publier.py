"""SCRUM-25 : formulaire de publication d'une échéance (réservé au délégué).
Interface conforme à la maquette SCRUM-23."""
import streamlit as st

from auth import exiger_connexion                 # fichier de connexion du délégué
from donnees import CLASSE, ajouter, lire          # fichier Google Sheets de l'équipe
from validation import valider_publication         # SCRUM-26

TYPES = ["Devoir", "Examen"]

st.set_page_config(page_title="Publier — ClassPlanner", page_icon="📝")
exiger_connexion()  # seul le délégué connecté voit cette page

st.title("Publier un devoir ou un examen")

modules = sorted(lire("modules")["module"].tolist())
if not modules:
    st.warning("Aucun module pour la classe. Ajoutez d'abord les modules.")
    st.stop()

with st.form("publication"):
    module = st.selectbox("Module *", modules, index=None, placeholder="Sélectionner un module")
    type_eval = st.radio("Type *", TYPES, index=None)
    date_eval = st.date_input("Date *", value=None, format="DD/MM/YYYY")
    description = st.text_area("Description (facultative)")
    st.caption("\\* Champs obligatoires")
    publier = st.form_submit_button("Publier", type="primary")

if publier:
    erreurs = valider_publication(module, type_eval, date_eval)
    if erreurs:
        for erreur in erreurs:
            st.error(erreur)
    else:
        ajouter("echeances", [CLASSE, module, type_eval, date_eval.isoformat(), description.strip()])
        st.success("Échéance publiée pour toute la classe.")
