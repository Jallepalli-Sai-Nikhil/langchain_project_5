from functools import lru_cache
from dotenv import load_dotenv
from pydantic_settings import SettingsConfigDict, BaseSettings
from pydantic import Field

class LLMSettings(BaseSettings):
    model: str = Field(default="google_genai:gemini-3.8-flash")
    temperature: float = Field(default=0,ge=0,le=2)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="LLM_",
        extra="ignore",
        frozen=True
    )


@lru_cache(maxsize=1)
def get_settings() -> LLMSettings:
    load_dotenv()
    return LLMSettings()