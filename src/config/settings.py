from pydantic_settings import BaseSettings , SettingsConfigDict

from pydantic import Field


class Settings(BaseSettings):
    
    embedding_model : str = Field(min_length=1,validation_alias='EMBEDDING_MODEL')
    chunk_size : int = Field(ge=0,validation_alias='CHUNK_SIZE')
    overlap_size : int = Field(ge=0,validation_alias='OVERLAP_SIZE')
    groq_api : str = Field(min_length=1,validation_alias='GROK_API')
    base_url : str = Field(min_length=1,validation_alias="BASE_URL")

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()