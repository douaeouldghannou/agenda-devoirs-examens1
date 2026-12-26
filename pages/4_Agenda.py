
"""Affiche les échéances à venir et permet de filtrer par type."""
import pandas as pd
import streamlit as st

from agenda import echeances_a_venir
from donnees import lire
from classe_publique import classe_du_lien

st.set_page_config(page_title="Agenda — ClassPlanner", page_icon="📅")
classe = classe_du_lien()

st.title("📅 Échéances à venir")

a_venir = echeances_a_venir(lire("echeances", classe))

# Filtrage par type
type_choisi = st.selectbox(
    "Filtrer par type",
    ["Tous", "Devoir", "Examen"]
)

if type_choisi != "Tous":
    a_venir = a_venir[
        a_venir["type"].astype(str).str.strip().str.lower()
        == type_choisi.lower()
    ]

# Affichage des échéances
if a_venir.empty:
    st.info("Aucune échéance ne correspond à ce filtre.")
else:
    for e in a_venir.itertuples():
        with st.container(border=True):
            st.markdown(f"**{e.date:%d/%m/%Y}** · {e.type}")
            st.markdown(f"#### {e.module}")

            with st.expander("Voir le détail"):
                st.write("**Module**", e.module)
                st.write("**Type**", e.type)
                st.write("**Date**", f"{e.date:%d/%m/%Y}")

                st.markdown("**Consigne**")
                if pd.notna(e.description) and str(e.description).strip():
                    st.text(str(e.description))
                else:
                    st.info("Aucune consigne renseignée.")
