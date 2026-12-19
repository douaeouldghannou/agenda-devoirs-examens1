
import streamlit as st

st.set_page_config(
    page_title="ClassPlanner",
    page_icon="📚",
    layout="wide"
)

st.title("📚 ClassPlanner")
st.subheader("Agenda des devoirs et examens")

st.write(
    "Bienvenue sur ClassPlanner, "
    "votre plateforme de gestion des devoirs et examens par classe."
)

st.divider()

if "mot_de_passe_delegue" in st.secrets:
    st.success("Le secret est bien configuré.")
else:
    st.error("Le secret est introuvable.")

st.info(
    "Utilisez le menu de navigation pour accéder "
    "aux différentes fonctionnalités de l'application."
)
