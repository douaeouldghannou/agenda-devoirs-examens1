from datetime import date, timedelta

import pandas as pd
import streamlit as st

from classe_publique import classe_du_lien
from donnees import lire

st.set_page_config(page_title="Vue par semaine", page_icon="🗓️", layout="wide")
classe = classe_du_lien()

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]

st.title("🗓️ Vue par semaine")
st.subheader(f"Classe {classe}")

st.session_state.setdefault("decalage_semaine", 0)


def semaine_precedente():
    st.session_state["decalage_semaine"] -= 1


def semaine_suivante():
    st.session_state["decalage_semaine"] += 1


def cette_semaine():
    st.session_state["decalage_semaine"] = 0


def convertir(serie):
    """Accepte les dates au format 2026-12-20 ou 20/12/2026."""
    iso = pd.to_datetime(serie, format="%Y-%m-%d", errors="coerce")
    fr = pd.to_datetime(serie, format="%d/%m/%Y", errors="coerce")
    return iso.fillna(fr).dt.date


# --- Navigation ---
col1, col2, col3 = st.columns(3)
col1.button("⬅️ Semaine précédente", on_click=semaine_precedente)
col2.button("📍 Cette semaine", on_click=cette_semaine)
col3.button("Semaine suivante ➡️", on_click=semaine_suivante)

aujourd_hui = date.today()
lundi = (
    aujourd_hui
    - timedelta(days=aujourd_hui.weekday())
    + timedelta(weeks=st.session_state["decalage_semaine"])
)
dimanche = lundi + timedelta(days=6)

st.header(f"Semaine du {lundi:%d/%m/%Y} au {dimanche:%d/%m/%Y}")

# --- Données de la semaine ---
echeances = lire("echeances", classe).copy()
echeances["jour"] = convertir(echeances["date"].astype(str))
echeances = echeances.dropna(subset=["jour"])
semaine = echeances[(echeances["jour"] >= lundi) & (echeances["jour"] <= dimanche)]

if semaine.empty:
    st.info("Aucune échéance cette semaine.")
else:
    st.caption(f"{len(semaine)} échéance(s) cette semaine.")

# --- Affichage jour par jour ---
for i in range(7):
    jour = lundi + timedelta(days=i)
    st.markdown(f"**{JOURS[i]} {jour:%d/%m}**")
    du_jour = semaine[semaine["jour"] == jour]
    if du_jour.empty:
        st.caption("Rien de prévu")
    for _, e in du_jour.iterrows():
        st.write(f"📘 **{e['module']}** · {e['type']} : {e['description']}")
