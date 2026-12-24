from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional

class EnquiryCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    phone: str = Field(min_length=8, max_length=30)
    event_type: str = Field(min_length=2, max_length=120)
    event_date: Optional[str] = None
    location: Optional[str] = None
    budget: Optional[str] = None
    guest_count: Optional[int] = Field(default=None, ge=1, le=100000)
    message: Optional[str] = Field(default=None, max_length=5000)

class StatusUpdate(BaseModel):
    status: str

class LoginRequest(BaseModel):
    username: str
    password: str
