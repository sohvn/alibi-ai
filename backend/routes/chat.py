from fastapi import APIRouter
from schemas.chat import Chat
from services.suspect import ask_suspect

router = APIRouter()

@router.post("/chat")
def chat(body: Chat):
    return {"reply": ask_suspect(body.message)}
