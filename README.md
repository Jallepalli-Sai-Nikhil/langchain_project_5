# langchain-project-5

A LangChain + Google Gemini assistant with parallel tool calling, exposed via both an interactive CLI and a FastAPI service.

## Features

- **Parallel Tool Calling** via `langchain.agents.create_agent`
- **4 Built-in Tools**:
  - `get_weather`: Current temperature and wind speed for a city (Open-Meteo)
  - `search_books`: Book search by title or author (Open Library)
  - `get_joke`: Random programming joke (JokeAPI)
  - `get_quote`: Random motivational quote (Quotable)
- **FastAPI Endpoints**:
  - `GET /health`: Service and loaded-tools health check
  - `POST /chat`: Validated JSON chat endpoint returning clean plain-text answers
- **Interactive CLI**: Terminal chat loop with input validation and error handling

## Project Structure

```text
src/langchain_project_5/
├── api/
│   └── app.py              # FastAPI app (/health, /chat)
├── chains/
│   └── primary_chain.py    # Agent setup with get_llm() and get_tools()
├── model/
│   └── BasePromptModel.py  # Pydantic prompt configuration model
├── prompt/
│   └── BasePrompt.py       # Prompt templates
├── tools/
│   ├── __init__.py         # Exports get_tools and all 4 tools
│   ├── _http.py            # Shared HTTP JSON helper
│   ├── books.py            # search_books tool
│   ├── jokes.py            # get_joke tool
│   ├── quote.py            # get_quote tool
│   └── weather.py          # get_weather tool
├── utils/
│   └── __init__.py         # Messages, responses, and get_text() helper
├── config.py               # Environment settings loader (LLMSettings)
├── llm.py                  # Cached chat model initializer
└── main.py                 # CLI entry point
```

## Setup

### 1. Install dependencies

Requires Python `>=3.10` and `uv`:

```bash
uv sync
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
LLM_MODEL=google_genai:gemini-2.5-flash
LLM_TEMPERATURE=0
```

## Usage

### Run the CLI

```bash
uv run python -m langchain_project_5.main
```

Or via the installed script entry point:

```bash
uv run langchain-project-5
```

### Run the FastAPI server

```bash
uv run fastapi dev src/langchain_project_5/api/app.py
```

### API Endpoints

#### `GET /health`

```json
{
  "status": "ok",
  "tools": ["get_weather", "search_books", "get_joke", "get_quote"]
}
```

#### `POST /chat`

Request:

```json
{
  "question": "What is the weather in Tokyo and tell me a programming joke?"
}
```

Response:

```json
{
  "answer": "..."
}
```
