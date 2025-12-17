from typing import List, Any, Optional
from langchain_chroma import Chroma
from app.core.interfaces.vector_store import VectorStore
from app.infrastructure.chroma.client import ChromaClientFactory

class ChromaVectorRepository(VectorStore):
    def __init__(self, embeddings: Any, persist_dir: Optional[str] = None):
        self.embeddings = embeddings
        self.persist_dir = persist_dir
        self.client = ChromaClientFactory.create_client(persist_dir)
        self._vector_store = None

    def clear_collection(self, collection_name: str) -> None:
        try:
            self.client.delete_collection(name=collection_name)
            print(f"Collection '{collection_name}' deleted successfully")
        except Exception as e:
            print(f"Collection '{collection_name}' does not exist or error deleting: {e}")

    def save(self, documents: List[Any], collection_name: str, clear_existing: bool = True) -> None:
        if clear_existing:
            self.clear_collection(collection_name)
        
        kwargs = {
            "documents": documents,
            "embedding": self.embeddings,
            "collection_name": collection_name,
            "client": self.client
        }
        
        if self.persist_dir:
            kwargs["persist_directory"] = self.persist_dir
            
        self._vector_store = Chroma.from_documents(**kwargs)

    def get_vector_store(self, collection_name: str) -> Chroma:
        return Chroma(
            client=self.client,
            collection_name=collection_name,
            embedding_function=self.embeddings
        )

    def add_documents(self, documents: List[Any], collection_name: str) -> None:
        vector_store = self.get_vector_store(collection_name)
        vector_store.add_documents(documents)
