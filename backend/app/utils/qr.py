import qrcode
import os
from app.core.config import settings

def generate_qr_code(user_id: int, event_id: int) -> str:
    """Generates a QR code and returns the file path"""
    qr_data = f"{user_id}:{event_id}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    filename = f"qr_{user_id}_{event_id}.png"
    filepath = os.path.join(settings.QR_DIR, filename)
    
    img.save(filepath)
    
    return f"/{settings.QR_DIR}/{filename}"
