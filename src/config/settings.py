from pathlib import Path

from pydantic_settings import BaseSettings , SettingsConfigDict

from pydantic import Field


class Settings(BaseSettings):
    
    embedding_model : str = Field(min_length=1,validation_alias='EMBEDDING_MODEL')
    chunk_size : int = Field(ge=0,validation_alias='CHUNK_SIZE')
    overlap_size : int = Field(ge=0,validation_alias='OVERLAP_SIZE')
    groq_api : str = Field(min_length=1,validation_alias='GROK_API')
    base_url : str = Field(min_length=1,validation_alias="BASE_URL")
    vector_db_name : str = Field(min_length=1,validation_alias="VECTOR_DB_NAME")                
    top_k : int = Field(ge=0,validation_alias='TOP_K')
    llm_model : str = Field(min_length=1,validation_alias="MODEL_NAME")
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        extra='ignore',
    )

settings = Settings()