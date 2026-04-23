from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    date_time: datetime
    location: str
    capacity: int
    eligible_departments: List[str]
    eligible_years: List[int]
    deadline: datetime

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    poster_url: Optional[str] = None
    is_eligible: Optional[bool] = None

    class Config:
        from_attributes = True

class EventListResponse(BaseModel):
    events: List[EventResponse]
