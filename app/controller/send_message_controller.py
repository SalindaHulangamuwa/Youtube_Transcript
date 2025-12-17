from app.models.schemas import ChatRequest
from app.services.graph.main import chat
from fastapi import HTTPException


async def send_message_controller(request: ChatRequest):
    try:
        answer = await chat(
            request.message,
            request.thread_id
        )
        return {
            "thread_id": request.thread_id,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
