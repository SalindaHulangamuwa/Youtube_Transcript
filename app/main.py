from fastapi import FastAPI
from app.api.routes import router


app = FastAPI(
    title="YouTube RAG API",
    version="1.0.0",
    contact={
        "name": "API Support",
        "email": "paramiwijesinghe05@gmail.com",
    },
)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")

@app.get("/health", tags=["Health"], summary="Check API health")
def health_check():
    return {"status": "ok"}