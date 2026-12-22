
"""SCRUM-12 : interface de filtrage des échéances par module."""

import streamlit as st

from donnees import lire
from agenda import echeances_a_venir
from filtrage import filtrer_par_module
from classe_publique import classe_du_lien

st.set_page_config(
    page_title="Filtrage — ClassPlanner",
    page_icon="🔎"
)
classe = classe_du_lien()

st.title("🔎 Filtrage des échéances par module")

# Récupération de tous les modules depuis Google Sheets
modules_df = lire("modules", classe)

modules = sorted(
    modules_df["module"].dropna().unique().tolist()
)

# Récupération des échéances à venir
echeances = echeances_a_venir(lire("echeances", classe))

if not modules:
    st.info("Aucun module disponible.")

else:
    module_choisi = st.selectbox(
        "Choisir un module :",
        ["Tous les modules"] + modules
    )

    # Filtrage des échéances selon le module choisi
    resultats = filtrer_par_module(echeances, module_choisi)

    if resultats.empty:
        st.warning("Aucune échéance trouvée pour ce module.")

    else:
        st.success(
            f"{len(resultats)} échéance(s) trouvée(s)"
        )

        for e in resultats.itertuples():
            with st.container(border=True):
                st.markdown(
                    f"**{e.date:%d/%m/%Y}** · {e.type}"
                )
                st.markdown(f"#### {e.module}")

                if e.description:
                    st.write(e.description)
