"""SCRUM-42 : modifier une échéance existante dans Google Sheets (onglet echeances)."""
from datetime import date

from donnees import CLASSE, _classeur  # connexion Google Sheets de l'équipe

ONGLET = "echeances"


def lister_echeances():
    """Renvoie les échéances de la classe, chacune avec son numéro de ligne dans la feuille."""
    lignes = _classeur().worksheet(ONGLET).get_all_records()
    resultat = []
    for numero, ligne in enumerate(lignes, start=2):  # ligne 1 = en-têtes
        if ligne.get("classe") == CLASSE:
            resultat.append({**ligne, "ligne": numero})
    return resultat


def modifier_echeance(ancienne: dict, module: str, type_eval: str, date_eval: date, description: str) -> bool:
    """Remplace l'échéance sur SA ligne (pas de doublon).
    Renvoie False si la ligne a changé entre-temps dans la feuille."""
    feuille = _classeur().worksheet(ONGLET)
    numero = ancienne["ligne"]
    actuelle = feuille.row_values(numero)
    attendue = [str(ancienne["classe"]), str(ancienne["module"]), str(ancienne["type"]), str(ancienne["date"])]
    if actuelle[:4] != attendue:
        return False
    feuille.update(
        range_name=f"B{numero}:E{numero}",
        values=[[module, type_eval, date_eval.isoformat(), description.strip()]],
    )
    return True
