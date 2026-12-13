from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from langchain_project_5.chains import get_chain
from langchain_project_5.tools import get_tools
from langchain_project_5.utils import get_text

app = FastAPI(title="LangChain Project 5")


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=4000, description="User question")

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Question cannot be empty.")
        return cleaned


class ChatResponse(BaseModel):
    answer: str


class HealthResponse(BaseModel):
    status: str
    tools: list[str]


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    try:
        tool_names = [tool.name for tool in get_tools()]
        return HealthResponse(status="ok", tools=tool_names)
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Service unhealthy: {exc}") from exc


@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    try:
        chain = get_chain()
        result = chain.invoke({"messages": [{"role": "user", "content": payload.question}]})
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to generate response: {exc}") from exc

    messages = result.get("messages") if isinstance(result, dict) else None
    if not messages:
        raise HTTPException(status_code=502, detail="Empty response from assistant.")

    answer = get_text(messages[-1])
    if not answer:
        raise HTTPException(status_code=502, detail="Assistant returned no text.")

    return ChatResponse(answer=answer)
