import os
import shutil
from fastapi import UploadFile
from app.core.config import settings

def save_upload_file(upload_file: UploadFile, destination_folder: str = settings.UPLOAD_DIR) -> str:
    """Saves an uploaded file and returns its path"""
    try:
        # Create a unique filename to prevent overwriting
        filename = f"{os.urandom(8).hex()}_{upload_file.filename}"
        file_path = os.path.join(destination_folder, filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)
            
        return f"/{destination_folder}/{filename}"
    finally:
        upload_file.file.close()
