from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    database_url: str
    jwt_secret: str = 'change-this-secret'
    jwt_algorithm: str = 'HS256'
    access_token_expire_minutes: int = 30
    openai_api_key: str = ''
    openai_model: str = 'gpt-4o-mini'
    upload_dir: str = 'app/uploads'
    confidence_threshold: float = 0.85
    class Config:
        env_file = '.env'
settings = Settings()
