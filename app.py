from datetime import date

import streamlit as st

from stockage import ajouter_evaluation, charger_evaluations
from validation import valider_publication

# Modules de la classe (à adapter ; la gestion des modules viendra dans une autre story)
MODULES = ["Gestion de projet", "Bases de données", "Développement web", "Réseaux", "Anglais"]
TYPES = ["Devoir", "Examen"]

st.title("Agenda des devoirs et examens")

if "mot_de_passe_delegue" in st.secrets:
    st.success("Le secret est bien configuré.")
else:
    st.error("Le secret est introuvable.")

# ---------- SCRUM-25 : formulaire de publication ----------
st.header("Publier une évaluation")

with st.form("publication"):
    module = st.selectbox("Module", MODULES, index=None, placeholder="Choisir un module")
    type_eval = st.radio("Type", TYPES, index=None, horizontal=True)
    date_eval = st.date_input("Date", value=None, format="DD/MM/YYYY")
    description = st.text_area("Description", placeholder="Ex. : chapitres 1 à 3, calculatrice autorisée")
    publier = st.form_submit_button("Publier")

if publier:
    erreurs = valider_publication(module, type_eval, date_eval)  # SCRUM-26
    if erreurs:
        for erreur in erreurs:
            st.error(erreur)
    else:
        ajouter_evaluation(module, type_eval, date_eval, description)
        st.success("Évaluation publiée pour toute la classe.")

# ---------- Liste des évaluations à venir ----------
st.header("Évaluations à venir")

aujourd_hui = date.today().isoformat()
a_venir = sorted(
    (e for e in charger_evaluations() if e["date"] >= aujourd_hui),
    key=lambda e: e["date"],
)

if not a_venir:
    st.info("Aucune évaluation prévue.")
else:
    for e in a_venir:
        jour = date.fromisoformat(e["date"]).strftime("%d/%m/%Y")
        st.markdown(f"**{jour}** · {e['type']} · {e['module']}")
        if e["description"]:
            st.caption(e["description"])
