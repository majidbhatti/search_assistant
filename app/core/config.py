from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Search Assistant"
    DATA_DIR: str = "data/clients"   # where we store client schemas
    DEBUG: bool = True


settings = Settings()
