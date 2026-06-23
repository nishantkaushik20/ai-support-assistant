from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=500
    )

    session_id: str = "default"


class AskResponse(BaseModel):
    response: str