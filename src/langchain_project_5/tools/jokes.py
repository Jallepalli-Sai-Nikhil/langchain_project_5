import httpx
from langchain_core.tools import tool
from ._http import fetch_json


@tool
def get_joke() -> str:
    """Get a random programming joke."""
    try:
        data = fetch_json(
            "https://v2.jokeapi.dev/joke/Programming",
            params={"type": "single"},
        )
        return data.get("joke") or "No joke found."
    except (httpx.HTTPError, TypeError, ValueError) as exc:
        return f"Unable to fetch joke: {exc}"