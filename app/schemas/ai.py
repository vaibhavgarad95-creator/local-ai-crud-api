
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class AIAskRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=5000,
    )


class AIAskResponse(BaseModel):
    id: int
    question: str
    answer: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
