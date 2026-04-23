from sqlalchemy.orm import Session
from app.models.event import Event
from app.models.registration import Registration
from app.models.attendance import Attendance

def get_admin_dashboard_stats(db: Session):
    total_events = db.query(Event).count()
    total_registrations = db.query(Registration).count()
    total_attendance = db.query(Attendance).count()
    
    return {
        "total_events": total_events,
        "total_registrations": total_registrations,
        "total_attendance": total_attendance
    }
