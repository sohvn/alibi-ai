from fastapi import APIRouter
from schemas.chat import Chat

router = APIRouter()

@router.post("/chat")
def chat(body: Chat):
    return {"reply": "You asked: " + body.message}
