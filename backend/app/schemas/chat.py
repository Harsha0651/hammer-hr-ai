from typing import Literal

from pydantic import BaseModel, Field


CountryCode = Literal["GB", "CA", "DK", "SE", "PL"]


class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=4000
    )

    country: CountryCode | None = None

    response_language: Literal[
        "auto", "en", "da", "sv", "pl", "fr"
    ] = "auto"


class ChatResponse(BaseModel):

    answer: str

    country: CountryCode | None = None

    status: str = "success"