from fastapi import APIRouter, Depends, UploadFile, File, Form, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
import json
from app.database import get_db
from app.schemas.event import EventResponse, EventListResponse
from app.services import event_service
from app.services.auth_service import get_current_admin_user, get_current_user
from app.models.user import User

router = APIRouter(prefix="/events", tags=["events"])

@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(
    title: str = Form(...),
    description: str = Form(None),
    date_time: datetime = Form(...),
    location: str = Form(...),
    capacity: int = Form(...),
    eligible_departments: str = Form("[]"), # Expecting JSON string
    eligible_years: str = Form("[]"),       # Expecting JSON string
    deadline: datetime = Form(...),
    poster: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user) # ADMIN ONLY
):
    # Parse JSON strings to lists
    try:
        departments_list = json.loads(eligible_departments)
        years_list = json.loads(eligible_years)
    except json.JSONDecodeError:
        departments_list = []
        years_list = []
        
    return event_service.create_event(
        db=db,
        title=title,
        description=description,
        date_time=date_time,
        location=location,
        capacity=capacity,
        eligible_departments=departments_list,
        eligible_years=years_list,
        deadline=deadline,
        poster=poster
    )

@router.get("", response_model=List[dict])
def get_events(
    db: Session = Depends(get_db),
    # Use Optional dependency for current_user so it works for unauthenticated users too,
    # but since prompt says "requires JWT" for other things, we'll try to get the token if provided.
    current_user: User = Depends(get_current_user)
):
    return event_service.get_all_events(db, current_user)

@router.get("/{id}", response_model=EventResponse)
def get_event(id: int, db: Session = Depends(get_db)):
    return event_service.get_event_by_id(db, id)
