
def validate_evidence(
    original_text: str,
    evidence: str
) -> bool:
    """
    Verifica se a evidência existe no material original.

    Retorna:
    True: se encontrar o trecho.
    False: se não encontrar.
    """

    if not original_text.strip():
        return False

    if not evidence.strip():
        return False

    normalized_text = " ".join(
        original_text.split()
    ).casefold()

    normalized_evidence = " ".join(
        evidence.split()
    ).casefold()

    return normalized_evidence in normalized_text
