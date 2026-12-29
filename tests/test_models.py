import pytest

from pydantic import ValidationError
from src.quizzia.models import Question


def test_question_with_valid_data():
    question = Question(
        question="O que é Python?",
        options=[
            "Uma linguagem de programação",
            "Um navegador",
            "Um sistema operacional",
            "Um banco de dados"
        ],
        correct_index=0,
        explanation="Python é uma linguagem de programação.",
        evidence="Python é uma linguagem de programação."
    )

    assert question.question == "O que é Python?"
    assert len(question.options) == 4
    assert question.correct_index == 0


def test_question_rejects_repeated_options():
    with pytest.raises(ValidationError):
        Question(
            question="O que é Python?",
            options=[
                "Uma linguagem",
                "Um navegador",
                "Um navegador",
                "Um banco de dados"
            ],
            correct_index=0,
            explanation="Python é uma linguagem.",
            evidence="Python é uma linguagem de programação."
        )


def test_question_rejects_invalid_correct_index():
    with pytest.raises(ValidationError):
        Question(
            question="O que é Python?",
            options=[
                "Uma linguagem",
                "Um navegador",
                "Um sistema",
                "Um banco de dados"
            ],
            correct_index=5,
            explanation="Python é uma linguagem.",
            evidence="Python é uma linguagem de programação."
        )