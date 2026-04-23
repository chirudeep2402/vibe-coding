from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.services.auth_service import get_current_admin_user, get_current_user
from app.services import dashboard_service, recommendation_service
from app.services.registration_service import get_user_events

router = APIRouter(tags=["dashboard"])

@router.get("/admin/dashboard")
def get_admin_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    return dashboard_service.get_admin_dashboard_stats(db)

@router.get("/users/dashboard")
def get_user_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    registered_events = get_user_events(db, current_user)
    recommended_events = recommendation_service.get_recommended_events(db, current_user)
    
    # Format registered events to just return the event details
    registered_events_list = [reg.event for reg in registered_events]
    
    return {
        "registered_events": registered_events_list,
        "recommended_events": recommended_events
    }
