from pydantic import BaseModel
from datetime import datetime
from app.schemas.event import EventResponse

class RegistrationResponse(BaseModel):
    message: str
    qr_code_url: str

class UserRegistrationResponse(BaseModel):
    id: int
    event: EventResponse
    registration_date: datetime

    class Config:
        from_attributes = True
