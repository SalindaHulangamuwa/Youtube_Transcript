from fastapi import APIRouter, HTTPException
from app.models.schemas import InitChatRequest, ChatRequest
from app.controller.initialize_chat_controller import  initialize_chat_controller
from app.controller.send_message_controller import send_message_controller


router = APIRouter()

@router.post("/init", status_code=201)
async def initialize_chat(request: InitChatRequest):
    return await initialize_chat_controller(str(request.url))


@router.post("/message")
async def send_message(request: ChatRequest):
    return await send_message_controller(request)
