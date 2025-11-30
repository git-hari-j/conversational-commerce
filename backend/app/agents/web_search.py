from app.core.config import settings
from typing import List

async def search_web(query: str) -> List[str]:
    """
    Returns a list of URLs to be scraped, based on the WEBSITES environment variable.
    """
    # The query is ignored for now, as we are only scraping the websites
    # specified in the .env file.
    websites = [site.strip() for site in settings.WEBSITES.split(',') if site.strip()]
    return websites
