import streamlit as st
from donnees import CLASSE, lire

st.set_page_config(page_title="Agenda", page_icon="📅")
st.title(f"Agenda de la classe {CLASSE}")

modules = lire("modules")
echeances = lire("echeances")

choix = st.selectbox(
    "Module", ["Tous les modules"] + sorted(modules["module"].tolist())
)
if choix != "Tous les modules":
    echeances = echeances[echeances["module"] == choix]

echeances = echeances.sort_values("date")

if echeances.empty:
    st.info("Aucune échéance pour le moment.")
else:
    st.dataframe(
        echeances[["date", "module", "type", "description"]], hide_index=True
    )
