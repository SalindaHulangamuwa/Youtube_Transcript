from pydantic import BaseModel, HttpUrl

class InitChatRequest(BaseModel):
    url: HttpUrl
    thread_id: str = "default_user"

class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default_user"

class ChatResponse(BaseModel):
    response: str