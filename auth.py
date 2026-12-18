import hmac
import streamlit as st


def est_connecte():
    return st.session_state.get("delegue", False)


def verifier(email, mot_de_passe):
    email_ok = hmac.compare_digest(
        email.strip().lower().encode(),
        st.secrets["email_delegue"].lower().encode(),
    )
    mdp_ok = hmac.compare_digest(
        mot_de_passe.encode(),
        st.secrets["mot_de_passe_delegue"].encode(),
    )
    return email_ok and mdp_ok


def deconnecter():
    st.session_state["delegue"] = False


def exiger_connexion():
    """À appeler en haut de toute page réservée au délégué."""
    if not est_connecte():
        st.warning("Cette page est réservée au délégué. Connectez-vous d'abord.")
        st.page_link("pages/1_Connexion.py", label="Aller à la connexion")
        st.stop()
