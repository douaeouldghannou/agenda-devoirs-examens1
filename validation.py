"""SCRUM-26 : contrôles du formulaire de publication (champs obligatoires)."""
from datetime import date, time
from typing import Optional

CHAMPS_OBLIGATOIRES = ("intitulé", "module", "type", "date", "heure")


def valider_publication(
    titre: Optional[str],
    module: Optional[str],
    type_eval: Optional[str],
    date_eval: Optional[date],
    heure_eval: Optional[time],
    aujourd_hui: Optional[date] = None,
) -> list[str]:
    """Renvoie la liste des messages d'erreur ; une liste vide = publication valide."""
    aujourd_hui = aujourd_hui or date.today()
    erreurs = []

    valeurs = {
        "intitulé": (titre or "").strip(),
        "module": module,
        "type": type_eval,
        "date": date_eval,
        "heure": heure_eval,
    }
    manquants = [nom for nom in CHAMPS_OBLIGATOIRES if not valeurs[nom]]
    if manquants:
        erreurs.append("Champ obligatoire manquant : " + ", ".join(manquants) + ".")

    if date_eval and date_eval < aujourd_hui:
        erreurs.append("La date est déjà passée : choisissez une date à venir.")

    return erreurs
