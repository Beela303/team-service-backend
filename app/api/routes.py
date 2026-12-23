from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import require_api_key
from app.repositories.feedback_repository import FeedbackRepository
from app.schemas.feedback import AnalyticsSummary, FeedbackCreate, FeedbackRead
from app.services.feedback_service import FeedbackService

router = APIRouter(prefix="/api", dependencies=[Depends(require_api_key)])

def get_service(db: Session = Depends(get_db)) -> FeedbackService:
    return FeedbackService(FeedbackRepository(db))

@router.post("/feedback", response_model=FeedbackRead, status_code=201)
def create_feedback(payload: FeedbackCreate, service: FeedbackService = Depends(get_service)):
    return service.create_feedback(payload)

@router.get("/feedback", response_model=list[FeedbackRead])
def list_feedback(
    limit: int = Query(default=100, ge=1, le=500),
    service: FeedbackService = Depends(get_service),
):
    return service.list_feedback(limit=limit)

@router.get("/analytics/summary", response_model=AnalyticsSummary)
def analytics_summary(service: FeedbackService = Depends(get_service)):
    return service.get_summary()
