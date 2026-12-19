
import os
from urllib.parse import urlsplit, urlunsplit

from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def normalize_url(url: str) -> str:
    """Normalize URLs to help identify duplicates."""

    try:
        parts = urlsplit(url.strip())

        return urlunsplit((
            parts.scheme.lower(),
            parts.netloc.lower(),
            parts.path.rstrip("/"),
            parts.query,
            ""
        ))
    except ValueError:
        return url.strip()


def search_web(query: str, max_results: int = 5) -> list:
    """Search the web and return clean, ranked results."""

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if max_results < 1:
        raise ValueError("max_results must be at least 1.")

    api_key = os.getenv("SEARCH_API_KEY")

    if not api_key:
        raise ValueError("Tavily API key is missing.")

    client = TavilyClient(api_key=api_key)

    response = client.search(
        query=query.strip(),
        max_results=max_results * 2,
        search_depth="basic"
    )

    results = []
    seen_urls = set()

    for item in response.get("results", []):
        title = (item.get("title") or "").strip()
        url = (item.get("url") or "").strip()
        content = (item.get("content") or "").strip()

        if not title or not url or not content:
            continue

        normalized_url = normalize_url(url)

        if normalized_url in seen_urls:
            continue

        seen_urls.add(normalized_url)

        results.append({
            "title": title,
            "url": url,
            "content": content,
            "score": float(item.get("score") or 0)
        })

    # Rank the valid, unique results by Tavily relevance score.
    results.sort(
        key=lambda source: source["score"],
        reverse=True
    )

    return results[:max_results]
