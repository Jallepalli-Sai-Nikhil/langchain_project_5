from .weather import get_weather
from .books import search_books
from .jokes import get_joke
from .quote import get_quote

def get_tools():
    # Gemini sees 4 tools, picks 1 or many in parallel
    return [get_weather, search_books, get_joke, get_quote]

__all__ = [
    "get_tools",
    "get_weather",
    "search_books",
    "get_joke",
    "get_quote",
]