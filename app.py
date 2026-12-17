
import streamlit as st

# ==========================================
# 1. CONFIGURATION DE LA PAGE
# ==========================================

st.set_page_config(
    page_title="ClassPlanner",
    page_icon="📚",
    layout="wide"
)

st.title("📚 ClassPlanner")
st.subheader("Gestion des modules")
st.write("Gérez les modules de votre classe facilement.")

# ==========================================
# 2. INITIALISATION DES DONNEES
# ==========================================

if "modules" not in st.session_state:
    st.session_state.modules = []

if "module_a_modifier" not in st.session_state:
    st.session_state.module_a_modifier = None

# ==========================================
# 3. AJOUTER UN MODULE
# ==========================================

st.header("➕ Ajouter un module")

with st.form("form_ajout_module"):
    nom_module = st.text_input("Nom du module")
    bouton_ajouter = st.form_submit_button("Ajouter")

    if bouton_ajouter:
        nom = nom_module.strip()

        if not nom:
            st.error("Le nom du module est obligatoire.")

        elif any(m.lower() == nom.lower()
                 for m in st.session_state.modules):
            st.error("Ce module existe déjà.")

        else:
            st.session_state.modules.append(nom)
            st.success("Module ajouté avec succès !")
            st.rerun()

st.divider()

# ==========================================
# 4. AFFICHER LA LISTE DES MODULES
# ==========================================

st.header("📋 Liste des modules")

if st.session_state.modules:

    for i, module in enumerate(st.session_state.modules):

        col1, col2, col3 = st.columns([5, 1, 1])

        with col1:
            st.write(f"📘 **{module}**")

        with col2:
            if st.button("✏️ Modifier", key=f"modifier_{i}"):
                st.session_state.module_a_modifier = i
                st.rerun()

        with col3:
            if st.button("🗑️ Supprimer", key=f"supprimer_{i}"):
                st.session_state.modules.pop(i)
                st.session_state.module_a_modifier = None
                st.success("Module supprimé avec succès !")
                st.rerun()

else:
    st.info("Aucun module disponible pour le moment.")

# ==========================================
# 5. MODIFIER UN MODULE
# ==========================================

if st.session_state.module_a_modifier is not None:

    index = st.session_state.module_a_modifier

    if index < len(st.session_state.modules):

        st.divider()
        st.header("✏️ Modifier un module")

        ancien_nom = st.session_state.modules[index]

        with st.form("form_modification"):
            nouveau_nom = st.text_input(
                "Nouveau nom du module",
                value=ancien_nom
            )

            col1, col2 = st.columns(2)

            with col1:
                bouton_modifier = st.form_submit_button(
                    "Enregistrer les modifications"
                )

            with col2:
                bouton_annuler = st.form_submit_button("Annuler")

            if bouton_modifier:
                nom = nouveau_nom.strip()

                if not nom:
                    st.error("Le nom du module est obligatoire.")

                elif any(
                    m.lower() == nom.lower()
                    for j, m in enumerate(st.session_state.modules)
                    if j != index
                ):
                    st.error("Ce nom de module existe déjà.")

                else:
                    st.session_state.modules[index] = nom
                    st.session_state.module_a_modifier = None
                    st.success("Module modifié avec succès !")
                    st.rerun()

            if bouton_annuler:
                st.session_state.module_a_modifier = None
                st.rerun()
