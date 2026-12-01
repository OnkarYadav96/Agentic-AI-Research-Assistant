from ddgs import DDGS
from ddgs.exceptions import DDGSException

# "auto" can fail when upstream engines time out before any results return.
_TEXT_BACKENDS = ("auto", "bing", "duckduckgo", "brave", "google")


def _normalize_results(items: list[dict]) -> list[dict]:
    return [
        {
            "title": item.get("title", ""),
            "url": item.get("href", item.get("url", "")),
            "snippet": item.get("body", ""),
        }
        for item in items
    ]


def search_web(query: str, max_results: int = 5) -> list[dict]:
    """Search the web and return research results."""
    last_error: Exception | None = None

    for backend in _TEXT_BACKENDS:
        try:
            with DDGS(timeout=15) as ddgs:
                results = list(
                    ddgs.text(query, max_results=max_results, backend=backend)
                )
            if results:
                return _normalize_results(results)
        except DDGSException as exc:
            last_error = exc
            continue
        except Exception as exc:
            raise RuntimeError(f"Web search failed: {exc}") from exc

    if last_error:
        raise RuntimeError(f"Web search failed: {last_error}") from last_error
    return []