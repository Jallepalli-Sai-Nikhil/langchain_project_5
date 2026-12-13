from pydantic import BaseModel, Field

class BasePromptModel(BaseModel):
    system: str = Field(default="You are a helpful assistant.")
    human: str = Field(default="{input}")
    temperature: float = Field(default=0, ge=0, le=2)

    model_config = {"frozen": True}