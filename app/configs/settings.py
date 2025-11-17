from environs import Env
from pydantic_settings import BaseSettings

env = Env()
env.read_env(".env")


class Settings(BaseSettings):
    STRATEGY_NAME: str = env.str("STRATEGY_NAME")


settings = Settings()
