"""SCRUM-25 : enregistrement des évaluations dans le fichier evaluations.json."""
import json
import uuid
from datetime import date, datetime
from pathlib import Path

FICHIER = Path(__file__).with_name("evaluations.json")


def charger_evaluations() -> list[dict]:
    """Renvoie toutes les évaluations enregistrées (liste vide si aucune)."""
    if not FICHIER.exists():
        return []
    try:
        return json.loads(FICHIER.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def ajouter_evaluation(module: str, type_eval: str, date_eval: date, description: str) -> dict:
    """Enregistre une nouvelle évaluation et la renvoie."""
    evaluation = {
        "id": uuid.uuid4().hex[:8],
        "module": module,
        "type": type_eval,
        "date": date_eval.isoformat(),
        "description": description.strip(),
        "publie_le": datetime.now().isoformat(timespec="minutes"),
    }
    evaluations = charger_evaluations()
    evaluations.append(evaluation)
    FICHIER.write_text(json.dumps(evaluations, ensure_ascii=False, indent=2), encoding="utf-8")
    return evaluation
