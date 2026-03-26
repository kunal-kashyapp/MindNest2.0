from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from .. import models, schemas, moderation
import secrets

router = APIRouter(prefix='/forum', tags=['forum'])

@router.post('/post', response_model=schemas.ForumPostOut)
async def create_post(payload: schemas.ForumPostCreate, token: str = None, db: Session = Depends(get_db)):
    author = token or 'anon-' + secrets.token_urlsafe(6)
    flagged, reason = moderation.moderate_text(payload.content)
    post = models.ForumPost(author_token=author, content=payload.content, flagged=flagged)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post

@router.get('/recent', response_model=list[schemas.ForumPostOut])
async def recent(db: Session = Depends(get_db)):
    posts = db.query(models.ForumPost).order_by(models.ForumPost.created_at.desc()).limit(50).all()
    for p in posts:
        p.author_token = None
    return posts
