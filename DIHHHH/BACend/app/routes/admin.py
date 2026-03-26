from fastapi import APIRouter, Header, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..db import get_db
from .. import models, auth

router = APIRouter(prefix='/admin', tags=['admin'])

@router.get('/summary')
async def summary(x_admin_token: str = Header(None), db: Session = Depends(get_db)):
    if not auth.validate_admin_token(x_admin_token):
        raise HTTPException(status_code=401, detail='Unauthorized')
    total_bookings = db.query(func.count(models.Booking.id)).scalar()
    total_forum = db.query(func.count(models.ForumPost.id)).scalar()
    flagged_posts = db.query(func.count(models.ForumPost.id)).filter(models.ForumPost.flagged==True).scalar()
    return {'total_bookings': total_bookings,'total_forum_posts': total_forum,'flagged_posts': flagged_posts}
