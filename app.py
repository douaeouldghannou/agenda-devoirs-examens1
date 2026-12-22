import streamlit as st
from classe_publique import classe_du_lien

st.set_page_config(
    page_title="ClassPlanner",
    page_icon="📚",
    layout="wide"
)

classe = classe_du_lien()

st.title("📚 ClassPlanner")
st.subheader(f"Agenda des devoirs et examens de la classe {classe}")

st.write(
    "Bienvenue sur ClassPlanner, "
    "votre plateforme de gestion des devoirs et examens par classe."
)

st.divider()

st.info(
    "Utilisez le menu de navigation pour consulter l'agenda "
    "et filtrer les échéances par module."
)
