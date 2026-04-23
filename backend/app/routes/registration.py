from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.user import User
from app.schemas.registration import RegistrationResponse, UserRegistrationResponse
from app.services import registration_service
from app.services.auth_service import get_current_user

router = APIRouter(tags=["registration"])

@router.post("/events/{event_id}/register", response_model=RegistrationResponse)
def register_for_event(
    event_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return registration_service.register_for_event(db, event_id, current_user)

@router.get("/users/me/events", response_model=List[UserRegistrationResponse])
def get_my_events(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return registration_service.get_user_events(db, current_user)
