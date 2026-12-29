
from pydantic import BaseModel, Field, field_validator


class Question(BaseModel):
    """
    Define a estrutura de uma pergunta do QuizIA.
    """

    question: str = Field(
        min_length=5,
        description="Enunciado da pergunta"
    )

    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Quatro alternativas possíveis"
    )

    correct_index: int = Field(
        ge=0,
        le=3,
        description="Posição da alternativa correta"
    )

    explanation: str = Field(
        min_length=5,
        description="Explicação da resposta correta"
    )

    evidence: str = Field(
        min_length=5,
        description="Trecho exato retirado do material de estudo"
    )

    @field_validator("options")
    @classmethod
    def validate_options(cls, options):
        """
        Impede alternativas vazias ou repetidas.
        """

        cleaned_options = [
            option.strip() for option in options
        ]

        if any(not option for option in cleaned_options):
            raise ValueError(
                "As alternativas não podem estar vazias."
            )

        normalized_options = [
            option.casefold() for option in cleaned_options
        ]

        if len(set(normalized_options)) != 4:
            raise ValueError(
                "As alternativas não podem ser repetidas."
            )

        return cleaned_options
