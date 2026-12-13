import httpx
from langchain_core.tools import tool
from ._http import fetch_json


@tool
def get_quote() -> str:
    """Get a random motivational quote."""
    try:
        data = fetch_json("https://api.quotable.io/random")
        content = data.get("content")
        author = data.get("author", "Unknown")
        return f"{content} - {author}" if content else "No quote found."
    except (httpx.HTTPError, TypeError, ValueError) as exc:
        return f"Unable to fetch quote: {exc}"