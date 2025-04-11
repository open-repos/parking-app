# parking/utils/serializers.py


def is_expanded(request, name: str) -> bool:
    """
    Vérifie si un champ est demandé via expand=... dans les query params.
    Exemple : ?expand=spot,lot
    """
    if not request:
        return False
    expand_param = request.query_params.get("expand", "")
    expanded_fields = [field.strip() for field in expand_param.split(",")]
    return name in expanded_fields
