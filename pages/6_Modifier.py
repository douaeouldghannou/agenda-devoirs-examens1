"""SCRUM-14 : le délégué modifie une échéance existante.
SCRUM-41 : formulaire prérempli + contrôle des champs.
SCRUM-42 : enregistrement dans Google Sheets."""
from datetime import date

import streamlit as st

from auth import exiger_connexion
from donnees import lire
from modification import lister_echeances, modifier_echeance
from validation import valider_publication

TYPES = ["Devoir", "Examen"]

st.set_page_config(page_title="Modifier — ClassPlanner", page_icon="✏️")
exiger_connexion()  # réservé au délégué

st.title("Modifier une échéance")

aujourd_hui = date.today().isoformat()
echeances = sorted(
    (e for e in lister_echeances() if str(e["date"]) >= aujourd_hui),
    key=lambda e: str(e["date"]),
)
if not echeances:
    st.info("Aucune échéance à venir à modifier.")
    st.stop()

def libelle(e):
    jour = date.fromisoformat(str(e["date"])).strftime("%d/%m/%Y")
    return f"{jour} · {e['type']} · {e['module']}"

choix = st.selectbox("Échéance à modifier", echeances, format_func=libelle)

modules = sorted(lire("modules")["module"].tolist())
if choix["module"] not in modules:
    modules.append(choix["module"])

# SCRUM-41 : formulaire prérempli avec les valeurs actuelles
with st.form(f"modification-{choix['ligne']}"):
    module = st.selectbox("Module *", modules, index=modules.index(choix["module"]))
    type_eval = st.radio("Type *", TYPES, index=TYPES.index(choix["type"]) if choix["type"] in TYPES else None)
    date_eval = st.date_input("Date *", value=date.fromisoformat(str(choix["date"])), format="DD/MM/YYYY")
    description = st.text_area("Description (facultative)", value=str(choix.get("description", "")))
    st.caption("\\* Champs obligatoires")
    enregistrer = st.form_submit_button("Enregistrer les modifications", type="primary")

if enregistrer:
    erreurs = valider_publication(module, type_eval, date_eval)
    if erreurs:
        for erreur in erreurs:
            st.error(erreur)
        st.info("Rien n'a été modifié : l'échéance enregistrée est conservée.")
    elif modifier_echeance(choix, module, type_eval, date_eval, description):  # SCRUM-42
        st.success("Échéance modifiée. Elle est à jour dans l'agenda.")
    else:
        st.warning("Cette échéance a changé entre-temps. Rechargez la page (F5) et recommencez.")
