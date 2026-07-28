from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Proyecto
    PROJECT_NAME: str
    ENVIRONMENT: str
    DEBUG: bool = False

    # PostgreSQL
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_PORT: int



    DATABASE_URL: str

    # FastAPI
    API_PORT: int

    # Chroma
    CHROMA_PORT: int

    # n8n
    N8N_PORT: int

    # OpenAI
    openai_api_key: str
    OPENAI_API_KEY: str = ""


    DEFAULT_MODEL: str = "gpt-5"
    DEFAULT_TEMPERATURE: float = 0.2
    MAX_OUTPUT_TOKENS: int = 3000

    
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()