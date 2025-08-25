from fastapi import APIRouter
from pydantic import BaseModel
from application.controllers.chat_controller import ChatController


class ChatRequest(BaseModel):
    input: str

router = APIRouter(prefix="/chat")
controller = ChatController()

@router.post("/response")
def chat_response(input: ChatRequest):
    return controller.get_chat_response(input.input)