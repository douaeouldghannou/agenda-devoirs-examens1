
"""SCRUM-12 : interface de filtrage des échéances par module."""

import streamlit as st

from donnees import lire
from agenda import echeances_a_venir
from filtrage import filtrer_par_module

st.set_page_config(page_title="Filtrage — ClassPlanner", page_icon="🔎")

st.title("🔎 Filtrage des échéances par module")

# Récupération des échéances à venir
echeances = echeances_a_venir(lire("echeances"))

if echeances.empty:
    st.info("Aucune échéance à venir.")
else:
    modules = sorted(echeances["module"].dropna().unique().tolist())

    module_choisi = st.selectbox(
        "Choisir un module :",
        ["Tous les modules"] + modules
    )

    resultats = filtrer_par_module(echeances, module_choisi)

    if resultats.empty:
        st.warning("Aucune échéance trouvée pour ce module.")
    else:
        st.success(f"{len(resultats)} échéance(s) trouvée(s)")

        for e in resultats.itertuples():
            with st.container(border=True):
                st.markdown(f"**{e.date:%d/%m/%Y}** · {e.type}")
                st.markdown(f"#### {e.module}")
                if e.description:
                    st.write(e.description)
