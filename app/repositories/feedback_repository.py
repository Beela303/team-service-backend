from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.feedback import Feedback

class FeedbackRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, *, source: str, rating: int, comment: str | None) -> Feedback:
        item = Feedback(source=source, rating=rating, comment=comment)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def list_recent(self, limit: int = 100) -> list[Feedback]:
        statement = select(Feedback).order_by(Feedback.created_at.desc(), Feedback.id.desc()).limit(limit)
        return list(self.db.scalars(statement).all())

    def summary(self) -> tuple[int, float | None, dict[int, int]]:
        total, average = self.db.execute(
            select(func.count(Feedback.id), func.avg(Feedback.rating))
        ).one()
        rows = self.db.execute(
            select(Feedback.rating, func.count(Feedback.id)).group_by(Feedback.rating)
        ).all()
        return int(total), float(average) if average is not None else None, {int(r): int(c) for r, c in rows}
