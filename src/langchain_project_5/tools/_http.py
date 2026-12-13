from typing import Any
import httpx


def fetch_json(url: str, params: dict[str, Any] | None = None, timeout: float = 10.0) -> dict[str, Any]:
    """Perform an HTTP GET request and return parsed JSON object."""
    response = httpx.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object response.")
    return data
