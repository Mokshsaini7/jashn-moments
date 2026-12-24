from sqlalchemy import Column, Integer, String, Text, Date, DateTime, func
from .database import Base

class Enquiry(Base):
    __tablename__ = "enquiries"
    id = Column(Integer, primary_key=True, index=True)
    reference = Column(String(24), unique=True, index=True, nullable=False)
    name = Column(String(120), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(30), nullable=False)
    event_type = Column(String(120), nullable=False)
    event_date = Column(String(30))
    location = Column(String(255))
    budget = Column(String(100))
    guest_count = Column(Integer, nullable=True)
    message = Column(Text)
    status = Column(String(30), default="pending", nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    reference = Column(String(24), unique=True, index=True, nullable=False)
    name = Column(String(120), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(30), nullable=False)
    event_type = Column(String(120), nullable=False)
    event_date = Column(String(30))
    location = Column(String(255))
    budget = Column(String(100))
    guest_count = Column(Integer, nullable=True)
    message = Column(Text)
    status = Column(String(30), default="pending", nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ContentItem(Base):
    __tablename__ = "content_items"
    id = Column(Integer, primary_key=True, index=True)
    kind = Column(String(40), index=True, nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    image_url = Column(Text)
    data_json = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
