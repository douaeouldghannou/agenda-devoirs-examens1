import streamlit as st
from auth import deconnecter, exiger_connexion
from donnees import CLASSE, lister_echeances_avec_ligne, supprimer_echeance

st.set_page_config(page_title="Supprimer une échéance", page_icon="🗑️", layout="wide")
exiger_connexion()

st.title("🗑️ Supprimer une échéance")
if st.button("Se déconnecter"):
    deconnecter()
    st.rerun()

st.session_state.setdefault("echeance_a_supprimer", None)

if "message" in st.session_state:
    st.success(st.session_state.pop("message"))
if "erreur" in st.session_state:
    st.error(st.session_state.pop("erreur"))

echeances = lister_echeances_avec_ligne(CLASSE)


def resume(valeurs):
    _, module, type_, date, description = valeurs
    return f"**{module}** · {type_} · {date} : {description}"


# --- Demande de confirmation (affichée en haut de la page) ---
cible = st.session_state["echeance_a_supprimer"]
if cible is not None:
    st.divider()
    st.warning(
        "Voulez-vous vraiment supprimer cette échéance ?\n\n"
        + resume(cible["valeurs"])
    )
    col1, col2 = st.columns(2)
    if col1.button("✅ Confirmer la suppression"):
        if supprimer_echeance(cible["ligne"], cible["valeurs"]):
            st.session_state["message"] = "Échéance supprimée avec succès !"
        else:
            st.session_state["erreur"] = (
                "Cette échéance a changé ou a déjà été supprimée. "
                "Rien n'a été supprimé."
            )
        st.session_state["echeance_a_supprimer"] = None
        st.rerun()
    if col2.button("↩️ Annuler"):
        st.session_state["echeance_a_supprimer"] = None
        st.rerun()
    st.divider()

# --- Liste des échéances ---
st.header("📋 Échéances publiées")
if not echeances:
    st.info("Aucune échéance à supprimer pour le moment.")

for e in echeances:
    col1, col2 = st.columns([6, 1])
    col1.write(resume(e["valeurs"]))
    if col2.button("🗑️ Supprimer", key=f"supprimer_{e['ligne']}"):
        st.session_state["echeance_a_supprimer"] = e
        st.rerun()
