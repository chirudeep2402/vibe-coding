from pydantic import BaseModel

class AttendanceScanRequest(BaseModel):
    qr_data: str

class AttendanceScanResponse(BaseModel):
    message: str
