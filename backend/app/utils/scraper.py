import httpx
from playwright.async_api import async_playwright
from selectolax.parser import HTMLParser
from typing import Optional
from app.core.logger import get_logger

logger = get_logger(__name__)

async def fetch_with_requests(url: str) -> Optional[str]:
    """Fetches a URL using httpx (requests-like library)."""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, follow_redirects=True)
            response.raise_for_status()
            return response.text
    except httpx.HTTPStatusError as e:
        logger.error(f"HTTP error occurred: {e}")
        return None

async def fetch_with_playwright(url: str) -> Optional[str]:
    """Fetches a URL using Playwright for dynamic content."""
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            await page.goto(url)
            content = await page.content()
            await browser.close()
            return content
    except Exception as e:
        logger.error(f"Playwright error occurred: {e}")
        return None

def parse_html(html: str) -> HTMLParser:
    """Parses HTML content using Selectolax."""
    return HTMLParser(html)
