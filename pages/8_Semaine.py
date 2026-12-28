from datetime import date, timedelta
from html import escape

import pandas as pd
import streamlit as st

from classe_publique import classe_du_lien
from donnees import lire

st.set_page_config(page_title="Vue par semaine", page_icon="🗓️", layout="wide")
classe = classe_du_lien()

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
MOIS = [
    "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre",
]
COULEURS = [
    "#EDE9E3", "#E0D8CC", "#D5E4E0", "#AFCBCB", "#DDA39C", "#E8D9B5", "#D9C8D9",
]

st.markdown(
    """<style>
.jour {border-radius: 18px; padding: 14px 10px; min-height: 380px; color: #4a2c2a;}
.entete {text-align: center; font-size: 1.15rem; padding-bottom: 8px;
         border-bottom: 1px solid #4a2c2a; margin-bottom: 10px;}
.entete small {font-size: 0.8rem; opacity: 0.75;}
.carte {background: rgba(255,255,255,0.65); border-radius: 12px;
        padding: 8px 10px; margin-bottom: 8px; font-size: 0.9rem;}
.badge {display: inline-block; color: white; border-radius: 8px;
        padding: 1px 8px; margin-left: 6px; font-size: 0.72rem;}
.vide {text-align: center; opacity: 0.55; font-size: 0.85rem; padding-top: 12px;}
.titre-semaine {text-align: center; font-size: 1.8rem; color: #8b5a4a;
                margin: 10px 0 18px 0;}
</style>""",
    unsafe_allow_html=True,
)

st.title("🗓️ Vue par semaine")
st.caption(f"Classe {classe}")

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


def titre_periode(debut, fin):
    if debut.month == fin.month:
        return f"Semaine du {debut.day} au {fin.day} {MOIS[fin.month - 1]} {fin.year}"
    return (
        f"Semaine du {debut.day} {MOIS[debut.month - 1]} "
        f"au {fin.day} {MOIS[fin.month - 1]} {fin.year}"
    )


def carte(e):
    est_examen = str(e["type"]).lower().startswith("exam")
    couleur = "#8b2e2e" if est_examen else "#3b6b7a"
    description = escape(str(e["description"])).replace("\n", "<br>")
    return (
        '<div class="carte">'
        f'<b>{escape(str(e["module"]))}</b>'
        f'<span class="badge" style="background:{couleur}">{escape(str(e["type"]))}</span>'
        f"<div>{description}</div>"
        "</div>"
    )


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

# --- Données de la semaine ---
echeances = lire("echeances", classe).copy()
echeances["jour"] = convertir(echeances["date"].astype(str))
echeances = echeances.dropna(subset=["jour"])
semaine = echeances[(echeances["jour"] >= lundi) & (echeances["jour"] <= dimanche)]

# Samedi et dimanche : affichés seulement s'ils contiennent une échéance
samedi = lundi + timedelta(days=5)
nb_jours = 7 if (semaine["jour"] >= samedi).any() else 5
fin_affichee = lundi + timedelta(days=nb_jours - 1)

st.markdown(
    f'<div class="titre-semaine">{titre_periode(lundi, fin_affichee)}</div>',
    unsafe_allow_html=True,
)

if semaine.empty:
    st.info("Aucune échéance cette semaine.")
else:
    st.caption(f"{len(semaine)} échéance(s) cette semaine.")

# --- Grille : une colonne par jour ---
colonnes = st.columns(nb_jours)
for i, colonne in enumerate(colonnes):
    jour = lundi + timedelta(days=i)
    du_jour = semaine[semaine["jour"] == jour]
    contenu = "".join(carte(e) for _, e in du_jour.iterrows())
    if not contenu:
        contenu = '<div class="vide">Rien de prévu</div>'
    colonne.markdown(
        f'<div class="jour" style="background:{COULEURS[i]}">'
        f'<div class="entete">{JOURS[i]}<br><small>{jour:%d/%m}</small></div>'
        f"{contenu}</div>",
        unsafe_allow_html=True,
    )
