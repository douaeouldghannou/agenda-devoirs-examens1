"""SCRUM-11 : liste des échéances à venir, triées par date (page étudiant)."""
import streamlit as st

from agenda import echeances_a_venir   # tri et filtre (SCRUM-11)
from donnees import lire   # fichier Google Sheets de l'équipe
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
            if e.description:
                st.write(e.description)
