
import streamlit as st
import donnees
from auth import deconnecter, exiger_connexion

# Vérification de connexion
exiger_connexion()

st.title("Gestion de la classe")
st.subheader("Gestion des modules")
st.write("Gérez les modules de votre classe.")

# Déconnexion
if st.button("Se déconnecter"):
    deconnecter()
    st.rerun()

st.divider()

# Chargement des modules depuis Google Sheets
try:
    df_modules = donnees.lire("modules")
    modules = df_modules["module"].dropna().tolist()
except Exception as e:
    st.error(f"Erreur lors du chargement des modules : {e}")
    st.stop()

# =====================================
# AJOUTER UN MODULE
# =====================================

st.header("➕ Ajouter un module")

with st.form("form_ajout_module"):
    nom_module = st.text_input("Nom du module")
    bouton_ajouter = st.form_submit_button("Ajouter")

    if bouton_ajouter:
        nom = nom_module.strip()

        if not nom:
            st.error("Le nom du module est obligatoire.")

        elif any(m.lower() == nom.lower() for m in modules):
            st.error("Ce module existe déjà.")

        else:
            try:
                donnees.ajouter(
                    "modules",
                    [donnees.CLASSE, nom]
                )
                st.success("Module ajouté avec succès !")
                st.rerun()

            except Exception as e:
                st.error(f"Erreur lors de l'ajout : {e}")

st.divider()

# =====================================
# AFFICHER LES MODULES
# =====================================

st.header("📋 Liste des modules")

if modules:

    st.dataframe(
        df_modules[["module"]],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================
    # MODIFIER UN MODULE
    # =====================================

    st.header("✏️ Modifier un module")

    module_a_modifier = st.selectbox(
        "Choisir le module à modifier",
        modules,
        key="module_modifier"
    )

    with st.form("form_modification"):
        nouveau_nom = st.text_input(
            "Nouveau nom du module",
            value=module_a_modifier
        )

        bouton_modifier = st.form_submit_button("Enregistrer")

        if bouton_modifier:
            nouveau_nom = nouveau_nom.strip()

            if not nouveau_nom:
                st.error("Le nom du module est obligatoire.")

            elif any(
                m.lower() == nouveau_nom.lower()
                for m in modules
                if m != module_a_modifier
            ):
                st.error("Ce nom de module existe déjà.")

            else:
                try:
                    resultat = donnees.modifier_module(
                        module_a_modifier,
                        nouveau_nom
                    )

                    if resultat:
                        st.success("Module modifié avec succès !")
                        st.rerun()
                    else:
                        st.error("Module introuvable.")

                except Exception as e:
                    st.error(f"Erreur lors de la modification : {e}")

    st.divider()

    # =====================================
    # SUPPRIMER UN MODULE
    # =====================================

    st.header("🗑️ Supprimer un module")

    module_a_supprimer = st.selectbox(
        "Choisir le module à supprimer",
        modules,
        key="module_supprimer"
    )

    if st.button("Supprimer le module"):

        try:
            df_echeances = donnees.lire("echeances")

            if module_a_supprimer in df_echeances["module"].values:
                st.warning(
                    "Impossible de supprimer ce module : "
                    "il possède déjà des échéances."
                )

            else:
                resultat = donnees.supprimer_module(
                    module_a_supprimer
                )

                if resultat:
                    st.success("Module supprimé avec succès !")
                    st.rerun()
                else:
                    st.error("Module introuvable.")

        except Exception as e:
            st.error(f"Erreur lors de la suppression : {e}")

else:
    st.info("Aucun module disponible pour le moment.")
