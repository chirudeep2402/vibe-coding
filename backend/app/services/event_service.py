from sqlalchemy.orm import Session
from fastapi import HTTPException, status, UploadFile
from typing import List, Optional
import json
from app.models.event import Event
from app.models.user import User
from app.utils.file_upload import save_upload_file
from datetime import datetime

def create_event(
    db: Session, 
    title: str, 
    description: str, 
    date_time: datetime, 
    location: str, 
    capacity: int, 
    eligible_departments: List[str], 
    eligible_years: List[int], 
    deadline: datetime, 
    poster: Optional[UploadFile] = None
):
    poster_url = None
    if poster:
        poster_url = save_upload_file(poster)
        
    new_event = Event(
        title=title,
        description=description,
        date_time=date_time,
        location=location,
        capacity=capacity,
        eligible_departments=eligible_departments,
        eligible_years=eligible_years,
        deadline=deadline,
        poster_url=poster_url
    )
    
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event

def get_all_events(db: Session, current_user: Optional[User] = None):
    events = db.query(Event).all()
    
    # Process events to include is_eligible flag if user is logged in
    result = []
    for event in events:
        event_dict = {
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "date_time": event.date_time,
            "location": event.location,
            "capacity": event.capacity,
            "eligible_departments": event.eligible_departments,
            "eligible_years": event.eligible_years,
            "deadline": event.deadline,
            "poster_url": event.poster_url,
            "is_eligible": None
        }
        
        if current_user:
            is_dept_eligible = not event.eligible_departments or current_user.department in event.eligible_departments
            is_year_eligible = not event.eligible_years or current_user.year in event.eligible_years
            event_dict["is_eligible"] = is_dept_eligible and is_year_eligible
            
        result.append(event_dict)
        
    return result

def get_event_by_id(db: Session, event_id: int):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    event_dict = {
        "id": event.id,
        "title": event.title,
        "description": event.description,
        "date_time": event.date_time,
        "location": event.location,
        "capacity": event.capacity,
        "eligible_departments": event.eligible_departments,
        "eligible_years": event.eligible_years,
        "deadline": event.deadline,
        "poster_url": event.poster_url
    }
    return event_dict
