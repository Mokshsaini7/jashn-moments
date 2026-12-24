import secrets
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Booking
from ..schemas import EnquiryCreate

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

@router.post("")
def create_booking(payload: EnquiryCreate, db: Session = Depends(get_db)):
    item = Booking(reference="JMB-" + secrets.token_hex(4).upper(), **payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return {"message": "Booking enquiry received", "reference": item.reference, "id": item.id}
