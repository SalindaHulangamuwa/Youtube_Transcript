# app/services/ingestion_service.py
from app.services.youtube_loader_service import YoutubeTranscriptLoader
from app.services.document_splitter_service import DocumentSplitter
from app.infrastructure.chroma.repository import ChromaVectorRepository
from app.core.factory import get_embeddings
from fastapi import HTTPException
from app.core.config import settings


loader = YoutubeTranscriptLoader()
splitter = DocumentSplitter()


vector_repo = ChromaVectorRepository(
    embeddings=get_embeddings(),
    persist_dir=settings.CHROMA_PERSIST_DIR if settings.IS_CHROMA_PERSISTENT else None
)

async def initialize_chat_controller(url: str) -> dict:

    try:
        documents = loader.load(url)
        chunks = splitter.split(documents)
  
        vector_repo.save(
            documents=chunks,
            collection_name="youtube_transcripts",
            clear_existing=True  
        )
        
        return {
            "status": "ready",
            "message": f"Knowledge base cleared and updated with new video. Total chunks: {len(chunks)}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

