import asyncio
import logging
from typing import List
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig, LLMConfig, LLMExtractionStrategy
from app.models.schemas import Product

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def scrape_and_extract_products(urls: List[str]) -> List[Product]:
    """
    Scrapes a list of URLs and extracts product information using crawl4ai.
    """
    products = []
    for url in urls:
        try:
            crawler = AsyncWebCrawler(
                url=url,
                run_config=CrawlerRunConfig(
                    llm_config=LLMConfig(
                        provider="azure_openai",  # Use the same provider as the rest of the app
                        extraction_strategy=LLMExtractionStrategy(
                            schema=Product.schema_json()
                        ),
                    )
                ),
            )
            result = await crawler.arun()
            if result and result.extracted_data:
                # crawl4ai returns a list of Pydantic models
                for item in result.extracted_data:
                    if isinstance(item, Product):
                        products.append(item)
        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            continue  # Log and move on
    return products
