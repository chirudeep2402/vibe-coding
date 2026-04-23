from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.event import Event
from app.models.registration import Registration
from app.models.user import User

def get_recommended_events(db: Session, current_user: User):
    """
    AI Recommendation Logic:
    - Fetch most popular events (highest registrations)
    - Filter by user's department
    - Filter by user's year
    - Return top 5 recommended events
    """
    
    # Query to count registrations per event
    registration_counts = db.query(
        Registration.event_id, 
        func.count(Registration.id).label('total_regs')
    ).group_by(Registration.event_id).subquery()
    
    # Fetch all events and join with registration counts
    query = db.query(Event, registration_counts.c.total_regs)\
        .outerjoin(registration_counts, Event.id == registration_counts.c.event_id)\
        .order_by(registration_counts.c.total_regs.desc().nullslast())
        
    events_with_counts = query.all()
    
    recommended_events = []
    
    for event, _ in events_with_counts:
        # Check eligibility
        is_dept_eligible = not event.eligible_departments or current_user.department in event.eligible_departments
        is_year_eligible = not event.eligible_years or current_user.year in event.eligible_years
        
        # Check if already registered
        is_registered = db.query(Registration).filter(
            Registration.event_id == event.id,
            Registration.user_id == current_user.id
        ).first() is not None
        
        if is_dept_eligible and is_year_eligible and not is_registered:
            recommended_events.append({
                "id": event.id,
                "title": event.title,
                "description": event.description,
                "date_time": event.date_time,
                "location": event.location,
                "capacity": event.capacity,
                "poster_url": event.poster_url
            })
            
        if len(recommended_events) >= 5:
            break
            
    return recommended_events
