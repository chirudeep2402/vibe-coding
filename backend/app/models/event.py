from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import relationship
from app.database import Base
import json

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text)
    date_time = Column(DateTime, nullable=False)
    location = Column(String)
    capacity = Column(Integer, nullable=False)
    
    # Store lists as JSON strings
    _eligible_departments = Column("eligible_departments", String)
    _eligible_years = Column("eligible_years", String)
    
    deadline = Column(DateTime, nullable=False)
    poster_url = Column(String)

    # Relationships
    registrations = relationship("Registration", back_populates="event")
    attendances = relationship("Attendance", back_populates="event")

    @property
    def eligible_departments(self):
        if self._eligible_departments:
            return json.loads(self._eligible_departments)
        return []

    @eligible_departments.setter
    def eligible_departments(self, value):
        self._eligible_departments = json.dumps(value)

    @property
    def eligible_years(self):
        if self._eligible_years:
            return json.loads(self._eligible_years)
        return []

    @eligible_years.setter
    def eligible_years(self, value):
        self._eligible_years = json.dumps(value)
