from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.services.auth_service import get_current_user
from app.utils.qr import generate_qr_code

router = APIRouter(prefix="/qr", tags=["qr"])

@router.get("/{event_id}")
def get_qr_code(
    event_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # This will generate and return the QR code path
    # In a real app, you might want to verify they are registered first
    qr_path = generate_qr_code(current_user.id, event_id)
    
    # Remove leading slash to make it a relative path for FileResponse
    # Ensure it's a valid path on disk
    file_path_on_disk = qr_path.lstrip('/')
    
    return FileResponse(file_path_on_disk, media_type="image/png")
