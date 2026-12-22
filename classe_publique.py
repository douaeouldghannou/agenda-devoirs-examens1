import streamlit as st
from donnees import classes_existantes


def classe_du_lien():
    """Lit ?classe=XX dans l'adresse, ou la classe mémorisée pendant la visite.
    Arrête la page avec une erreur si elle est absente ou inconnue."""
    code = str(st.query_params.get("classe", "")).strip()
    if not code:
        code = st.session_state.get("classe", "")

    if not code:
        st.error(
            "Lien incomplet : la classe est manquante. "
            "Demandez le lien à votre délégué."
        )
        st.stop()
    if code not in classes_existantes():
        st.error(
            f"La classe « {code} » n'existe pas. "
            "Vérifiez le lien reçu de votre délégué."
        )
        st.stop()

    st.session_state["classe"] = code
    st.query_params["classe"] = code
    return code
