import streamlit as st
from auth import deconnecter, exiger_connexion

exiger_connexion()
st.title("Gestion de la classe")

if st.button("Se déconnecter"):
    deconnecter()
    st.rerun()
