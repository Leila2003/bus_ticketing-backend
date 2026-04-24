# app/routers/reports.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import report_service
from app.auth.auth import get_current_admin

router = APIRouter(prefix="/reports", tags=["Reports"])


# Admin only — get full report
@router.get("/")
def get_reports(
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return report_service.get_reports(db)