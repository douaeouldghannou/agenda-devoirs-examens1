"""Affiche les échéances à venir et leur détail dans l’agenda étudiant."""
import pandas as pd
import streamlit as st

from agenda import echeances_a_venir
from donnees import lire
from classe_publique import classe_du_lien

st.set_page_config(page_title="Agenda — ClassPlanner", page_icon="📅")
classe = classe_du_lien()

st.title("📅 Échéances à venir")

a_venir = echeances_a_venir(lire("echeances", classe))

if a_venir.empty:
    st.info("Aucune échéance à venir")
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
