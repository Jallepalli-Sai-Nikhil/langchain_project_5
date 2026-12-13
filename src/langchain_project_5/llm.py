from functools import lru_cache
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

from .config import get_settings

@lru_cache(maxsize=1)
def get_llm() -> BaseChatModel:
    settings = get_settings()

    return init_chat_model(
        model=settings.model,
        temperature=settings.temperature
    )