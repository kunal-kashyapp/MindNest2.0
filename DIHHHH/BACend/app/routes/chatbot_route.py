from fastapi import APIRouter, Depends
from ..schemas import ChatRequest, ChatResponse
from ..chatbot import get_chatbot_reply
from ..db import get_db
from .. import models

router = APIRouter(prefix='/chat', tags=['chatbot'])

@router.post('/reply', response_model=ChatResponse)
async def reply(req: ChatRequest, db=Depends(get_db)):
    reply = await get_chatbot_reply(req.message, context={'context': req.context})
    log = models.InteractionLog(kind='chatbot', meta=req.message)
    db.add(log)
    db.commit()
    return {'reply': reply}
