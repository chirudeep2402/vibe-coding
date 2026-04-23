from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.attendance import AttendanceScanRequest, AttendanceScanResponse
from app.services import attendance_service
from app.services.auth_service import get_current_admin_user

router = APIRouter(prefix="/attendance", tags=["attendance"])

@router.post("/scan", response_model=AttendanceScanResponse)
def scan_attendance(
    scan_data: AttendanceScanRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin_user) # Assuming only admins can scan attendance
):
    return attendance_service.record_attendance(db, scan_data)
