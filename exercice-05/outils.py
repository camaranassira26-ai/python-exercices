# Exercice 05 : module de fonctions réutilisables


def convertir_note(texte):
    """Convertit "12,5" en 12.5. Renvoie None si le texte est invalide."""
    try:
        return float(texte.replace(",", "."))
    except ValueError:
        return None


def moyenne(valeurs):
    """Moyenne d'une liste de nombres."""
    return sum(valeurs) / len(valeurs)


def mention(note):
    """Mention correspondant à une note (reprise de l'exercice 02)."""
    if note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    else:
        return "Aucune"
