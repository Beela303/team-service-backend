from app.repositories.feedback_repository import FeedbackRepository
from app.schemas.feedback import AnalyticsSummary, FeedbackCreate

class FeedbackService:
    def __init__(self, repository: FeedbackRepository):
        self.repository = repository

    def create_feedback(self, payload: FeedbackCreate):
        return self.repository.create(
            source=payload.source, rating=payload.rating, comment=payload.comment
        )

    def list_feedback(self, limit: int = 100):
        return self.repository.list_recent(limit=limit)

    def get_summary(self) -> AnalyticsSummary:
        total, average, ratings = self.repository.summary()
        return AnalyticsSummary(total_feedback=total, average_rating=average, ratings=ratings)
