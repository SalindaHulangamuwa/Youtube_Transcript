from abc import ABC, abstractmethod
from typing import List, Any, Optional

class VectorStore(ABC):
    
    @abstractmethod
    def add_documents(self, documents: List[Any], collection_name: str) -> None:
        """Add documents to the vector store."""
        pass

    @abstractmethod
    def get_vector_store(self, collection_name: str) -> Any:
        """Get the underlying vector store object."""
        pass

    @abstractmethod
    def clear_collection(self, collection_name: str) -> None:
        """Clear a specific collection."""
        pass

    @abstractmethod
    def save(self, documents: List[Any], collection_name: str, clear_existing: bool = True) -> None:
        """Save documents to the vector store, optionally clearing existing ones."""
        pass
