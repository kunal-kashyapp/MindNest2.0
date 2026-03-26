from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from .. import models, schemas

router = APIRouter(prefix='/wellness', tags=['wellness'])

@router.get('/', response_model=list[schemas.WellnessResourceOut])
async def list_resources(lang: str = 'all', db: Session = Depends(get_db)):
    q = db.query(models.WellnessResource)
    if lang != 'all':
        q = q.filter(models.WellnessResource.lang == lang)
    return q.all()

@router.get('/impact')
async def impact():
    return {'title':'Impact & Reach','visual':{'background':'soft-gradient'}}
