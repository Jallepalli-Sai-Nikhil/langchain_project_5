import httpx
from langchain_core.tools import tool
from ._http import fetch_json


@tool
def search_books(query: str) -> str:
    """Search books by title/author."""
    query = query.strip()
    if not query:
        return "Please provide a book search query."

    try:
        data = fetch_json(
            "https://openlibrary.org/search.json",
            params={"q": query, "limit": 3},
        )
        books = [
            f"{b.get('title', 'Unknown title')} by {(b.get('author_name') or ['Unknown'])[0]}"
            for b in data.get("docs", [])
        ]
        return "\n".join(books) if books else "No books found."
    except (httpx.HTTPError, TypeError, ValueError) as exc:
        return f"Unable to search books: {exc}"