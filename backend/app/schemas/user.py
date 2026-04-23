from pydantic import BaseModel, EmailStr
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: EmailStr
    department: str
    year: int

class UserResponse(UserBase):
    id: int
    role: str

    class Config:
        from_attributes = True
