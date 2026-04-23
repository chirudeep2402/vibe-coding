from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.attendance import Attendance
from app.models.registration import Registration
from app.models.event import Event
from app.schemas.attendance import AttendanceScanRequest

def record_attendance(db: Session, scan_data: AttendanceScanRequest):
    qr_data = scan_data.qr_data
    try:
        user_id_str, event_id_str = qr_data.split(":")
        user_id = int(user_id_str)
        event_id = int(event_id_str)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid QR format")
        
    # Check if event exists
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
        
    # Check if user is registered for the event
    registration = db.query(Registration).filter(
        Registration.user_id == user_id,
        Registration.event_id == event_id
    ).first()
    
    if not registration:
        raise HTTPException(status_code=400, detail="User is not registered for this event")
        
    # Prevent duplicate attendance
    existing_attendance = db.query(Attendance).filter(
        Attendance.user_id == user_id,
        Attendance.event_id == event_id
    ).first()
    
    if existing_attendance:
        raise HTTPException(status_code=400, detail="Attendance already recorded")
        
    # Record attendance
    new_attendance = Attendance(user_id=user_id, event_id=event_id)
    db.add(new_attendance)
    db.commit()
    
    return {"message": "Attendance successfully recorded"}
