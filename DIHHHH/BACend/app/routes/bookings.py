from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, models, auth
from ..db import get_db

router = APIRouter(prefix='/bookings', tags=['bookings'])

@router.post('/create', response_model=schemas.BookingOut)
async def create_booking(b: schemas.BookingCreate, db: Session = Depends(get_db)):
    token = auth.create_booking_token()
    booking = models.Booking(token=token, student_note=b.student_note, scheduled_for=b.scheduled_for)
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking

@router.get('/{token}', response_model=schemas.BookingOut)
async def get_booking(token: str, db: Session = Depends(get_db)):
    booking = db.query(models.Booking).filter(models.Booking.token == token).first()
    if not booking:
        raise HTTPException(status_code=404, detail='Booking not found')
    return booking
