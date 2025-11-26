from app.utils.scraper import fetch_with_playwright, parse_html
from typing import List

async def search_web(query: str) -> List[str]:
    """
    Performs a web search for the given query and returns a list of URLs.
    Uses DuckDuckGo as the search engine.
    """
    search_url = f"https://duckduckgo.com/html/?q={query}"

    html = await fetch_with_playwright(search_url)
    if not html:
        return []

    tree = parse_html(html)

    links = tree.css("a.result__a")

    urls = [link.attributes.get('href') for link in links if link.attributes.get('href')]

    return urls[:10]  # Return the top 10 results
