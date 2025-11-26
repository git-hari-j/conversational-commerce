from app.utils.scraper import fetch_with_requests, fetch_with_playwright
from typing import Optional

async def scrape_page(url: str) -> Optional[str]:
    """
    Scrapes a given URL and returns the HTML content.
    Tries a simple request first, then falls back to Playwright.
    """

    html = await fetch_with_requests(url)
    if not html:
        html = await fetch_with_playwright(url)

    return html
