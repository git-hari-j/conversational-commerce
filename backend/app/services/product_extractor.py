from app.utils.scraper import parse_html
from app.models.schemas import Product
from typing import Optional

def extract_product_data_from_html(url: str, html: str) -> Optional[Product]:
    """
    Extracts product data from HTML content using CSS selectors.
    """
    if not html:
        return None

    tree = parse_html(html)

    # NOTE: These are generic selectors and will likely need to be improved for specific sites.
    # A more advanced implementation would use an LLM to identify the correct selectors.
    title_selectors = ["h1", "[class*='title']", "[id*='title']"]
    price_selectors = ["[class*='price']", "[id*='price']"]
    image_selectors = ["img[class*='product']", "img[id*='product']", "img[alt*='product']"]

    title = None
    for selector in title_selectors:
        if tree.css_first(selector):
            title = tree.css_first(selector).text(strip=True)
            break

    price = None
    for selector in price_selectors:
        if tree.css_first(selector):
            price = tree.css_first(selector).text(strip=True)
            break

    image = None
    for selector in image_selectors:
        if tree.css_first(selector):
            image = tree.css_first(selector).attributes.get('src')
            break

    if not title or not price:
        # Here you could add a fallback to an LLM-based extractor
        return None

    return Product(
        title=title,
        price=price,
        image=image,
        source_url=url,
    )
