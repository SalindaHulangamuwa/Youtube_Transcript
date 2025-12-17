from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    # ANTHROPIC_API_KEY: str
    # GOOGLE_API_KEY: str
    HF_TOKEN: str
    CHROMA_PERSIST_DIR: str = "./chroma_db"
    IS_CHROMA_PERSISTENT: bool = False
    MODEL_NAME: str = "gpt-4o-mini" 
    LLM_PROVIDER: str = "openai" # openai, google, anthropic
    EMBEDDING_MODEL: str = "BAAI/bge-m3"
    EMBEDDING_PROVIDER: str = "huggingface" # openai, google, huggingface

    class Config:
        env_file = ".env"

settings = Settings()