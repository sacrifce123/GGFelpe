from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY = "test"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 8