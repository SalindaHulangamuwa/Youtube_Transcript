import os
import chromadb
from typing import Optional

class ChromaClientFactory:
    @staticmethod
    def create_client(persist_dir: Optional[str] = None) -> chromadb.ClientAPI:
        if persist_dir:
            os.makedirs(persist_dir, exist_ok=True)
            return chromadb.PersistentClient(path=persist_dir)
        else:
            return chromadb.Client()
