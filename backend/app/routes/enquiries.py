import secrets
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Enquiry
from ..schemas import EnquiryCreate

router = APIRouter(prefix="/api/enquiries", tags=["enquiries"])

def make_ref():
    return "JM-" + secrets.token_hex(4).upper()

@router.post("")
def create_enquiry(payload: EnquiryCreate, db: Session = Depends(get_db)):
    item = Enquiry(reference=make_ref(), **payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return {"message": "Enquiry received", "reference": item.reference, "id": item.id}
