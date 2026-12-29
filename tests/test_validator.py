
import pytest

from src.quizzia.validator import validate_evidence


def test_accepts_evidence_that_exists():
    original_text = (
        "Python é uma linguagem de programação "
        "de alto nível."
    )

    evidence = "Python é uma linguagem de programação"

    result = validate_evidence(original_text, evidence)

    assert result is True


def test_rejects_evidence_that_does_not_exist():
    original_text = (
        "Python é uma linguagem de programação."
    )

    evidence = "Python foi criado para desenvolver jogos."

    result = validate_evidence(original_text, evidence)

    assert result is False


def test_accepts_different_uppercase_and_lowercase():
    original_text = "Python é uma linguagem de programação."

    evidence = "PYTHON É UMA LINGUAGEM DE PROGRAMAÇÃO."

    result = validate_evidence(original_text, evidence)

    assert result is True


def test_rejects_empty_evidence():
    original_text = "Python é uma linguagem de programação."

    result = validate_evidence(original_text, "")

    assert result is False
