"""SCRUM-26 : contrôles du formulaire de publication (champs obligatoires)."""
from datetime import date
from typing import Optional


def valider_publication(
    module: Optional[str],
    type_eval: Optional[str],
    date_eval: Optional[date],
    aujourd_hui: Optional[date] = None,
) -> list[str]:
    """Renvoie la liste des messages d'erreur ; une liste vide = publication valide.

    Champs obligatoires : module, type, date. La description est facultative.
    """
    aujourd_hui = aujourd_hui or date.today()
    erreurs = []

    manquants = []
    if not module:
        manquants.append("module")
    if not type_eval:
        manquants.append("type")
    if not date_eval:
        manquants.append("date")
    if manquants:
        erreurs.append("Champ obligatoire manquant : " + ", ".join(manquants) + ".")

    if date_eval and date_eval < aujourd_hui:
        erreurs.append("La date est déjà passée : choisissez une date à venir.")

    return erreurs
