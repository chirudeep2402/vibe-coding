from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime
from app.models.event import Event
from app.models.user import User
from app.models.registration import Registration
from app.utils.qr import generate_qr_code

def register_for_event(db: Session, event_id: int, current_user: User):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
        
    # Check deadline
    if datetime.utcnow() > event.deadline:
        raise HTTPException(status_code=400, detail="Registration deadline has passed")
        
    # Check eligibility
    is_dept_eligible = not event.eligible_departments or current_user.department in event.eligible_departments
    is_year_eligible = not event.eligible_years or current_user.year in event.eligible_years
    
    if not (is_dept_eligible and is_year_eligible):
        raise HTTPException(status_code=403, detail="You are not eligible to register for this event")
        
    # Check duplicate registration
    existing_registration = db.query(Registration).filter(
        Registration.user_id == current_user.id,
        Registration.event_id == event_id
    ).first()
    
    if existing_registration:
        raise HTTPException(status_code=400, detail="You are already registered for this event")
        
    # Check capacity
    current_registrations = db.query(Registration).filter(Registration.event_id == event_id).count()
    if current_registrations >= event.capacity:
        raise HTTPException(status_code=400, detail="Event capacity reached")
        
    # Register user
    new_registration = Registration(
        user_id=current_user.id,
        event_id=event_id
    )
    db.add(new_registration)
    db.commit()
    db.refresh(new_registration)
    
    # Generate QR Code
    qr_code_path = generate_qr_code(current_user.id, event_id)
    
    return {
        "message": "Successfully registered for the event",
        "qr_code_url": qr_code_path
    }

def get_user_events(db: Session, current_user: User):
    registrations = db.query(Registration).filter(Registration.user_id == current_user.id).all()
    return registrations
