# utils/__init__.py

class Msg:
    THINKING = "Thinking..."
    WELCOME = "Hi! How can I help you?"
    BYE = "Bye! See you again."
    SUCCESS = "Done!"
    ERROR = "Something went wrong. Try again."
    NO_RESULT = "No results found."
    NO_API_KEY = "API key missing. Check .env file."

class Response:
    GREETING = "Hello! I am your LangChain assistant."
    DONE = "Task completed."
    EMPTY = "Please enter something."

def get_text(message) -> str:
    """Extract clean plain text from a LangChain message or string."""
    content = getattr(message, "content", message)
    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(str(block.get("text", "")))
        return "".join(parts).strip()

    return str(content).strip() if content is not None else ""