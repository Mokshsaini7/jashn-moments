from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db
from ..models import Enquiry, Booking
from ..auth import require_admin
from ..schemas import StatusUpdate

router = APIRouter(prefix="/api/admin", tags=["admin"], dependencies=[Depends(require_admin)])

@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return {
        "total_enquiries": db.query(Enquiry).count(),
        "pending_enquiries": db.query(Enquiry).filter(Enquiry.status == "pending").count(),
        "confirmed_bookings": db.query(Booking).filter(Booking.status == "confirmed").count(),
        "total_bookings": db.query(Booking).count()
    }

@router.get("/enquiries")
def list_enquiries(db: Session = Depends(get_db)):
    rows = db.query(Enquiry).order_by(Enquiry.created_at.desc()).all()
    return {"items": [{c.name: getattr(x, c.name) for c in Enquiry.__table__.columns} for x in rows]}

@router.patch("/enquiries/{item_id}")
def update_enquiry(item_id: int, payload: StatusUpdate, db: Session = Depends(get_db)):
    if payload.status not in {"pending", "contacted", "confirmed", "cancelled", "archived"}:
        raise HTTPException(400, "Invalid status")
    item = db.get(Enquiry, item_id)
    if not item: raise HTTPException(404, "Enquiry not found")
    item.status = payload.status; db.commit()
    return {"message": "Updated"}

@router.delete("/enquiries/{item_id}")
def delete_enquiry(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Enquiry, item_id)
    if not item: raise HTTPException(404, "Enquiry not found")
    db.delete(item); db.commit()
    return {"message": "Deleted"}
