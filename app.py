import streamlit as st

st.title("Agenda des devoirs et examens")
st.write("Application en construction.")

if "mot_de_passe_delegue" in st.secrets:
    st.success("Le secret est bien configuré.")
else:
    st.error("Le secret est introuvable.")
