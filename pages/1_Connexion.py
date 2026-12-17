import streamlit as st
from auth import deconnecter, est_connecte, verifier

st.title("Connexion du délégué")

if est_connecte():
    st.success("Vous êtes connecté.")
    st.page_link("pages/2_Gestion.py", label="Aller à la gestion de la classe")
    if st.button("Se déconnecter"):
        deconnecter()
        st.rerun()
    st.stop()

with st.form("connexion"):
    email = st.text_input("E-mail")
    mot_de_passe = st.text_input("Mot de passe", type="password")
    valider = st.form_submit_button("Se connecter")

if valider:
    if verifier(email, mot_de_passe):
        st.session_state["delegue"] = True
        st.switch_page("pages/2_Gestion.py")
    else:
        st.error("E-mail ou mot de passe incorrect.")
