
from datetime import date

def age(annee_naissance: int) -> str:
    annee_courante = date.today().year
    age_calcule = annee_courante - annee_naissance
    return f"Votre âge est {age_calcule} ans."
