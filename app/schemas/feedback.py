from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class FeedbackCreate(BaseModel):
    source: str = Field(min_length=1, max_length=40, pattern=r"^[a-zA-Z0-9_-]+$")
    rating: int = Field(ge=1, le=5)
    comment: str | None = Field(default=None, max_length=2000)

class FeedbackRead(BaseModel):
    id: int
    source: str
    rating: int
    comment: str | None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class AnalyticsSummary(BaseModel):
    total_feedback: int
    average_rating: float | None
    ratings: dict[int, int]
