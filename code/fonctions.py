def statut(jours: int) -> str:
    """Renvoie le statut d'un adhérent selon son nombre de jours de retard."""
    if jours == 0:
        return "ok"
    elif jours <= 14:
        return "relance"
    else:
        return "suspendu"